"""固定したRETRO候補の収録内容・出所・再現性を照合する。"""
import argparse
import gzip
from collections import Counter, defaultdict
from hashlib import sha256
import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import stat
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "RETRO.muxthm"
DISTRIBUTION_NOTICES = ("LICENSE", "LICENSE-ASSETS", "NOTICE.md")
BOOT = "640x480/image/bootlogo.bmp"
CHARGE = "640x480/image/charge.bmp"
SOURCE_ARCHIVE = "materials/source/RETRO_materials_v0.3.zip"
MANIFEST = ROOT / "docs/release-package-manifest.json"
SECRET_SIGNATURE = re.compile(
    rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,}"
    rb"|AKIA[A-Z0-9]{16}|AIza[A-Za-z0-9_-]{35}|ya29\.[A-Za-z0-9_-]{20,}|xox[baprs]-[0-9A-Za-z-]+"
    rb"|(?im:^[ \t]*(?:access_token|refresh_token|client_secret|password|api_key)\s*[:=]\s*\S+)"
)


def digest(data):
    return sha256(data).hexdigest()


def run(*args):
    return subprocess.check_output(args, cwd=ROOT)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_png(data):
    require(data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR", "PNG形式が不正です")
    return list(struct.unpack_from(">II", data, 16))


def inspect_bmp(data):
    require(data[:2] == b"BM" and len(data) >= 54, "BMPヘッダーが不正です")
    size, _, _, offset = struct.unpack_from("<IHHI", data, 2)
    dib, width, height, planes, depth, compression = struct.unpack_from("<IiiHHI", data, 14)
    stride = ((width * depth + 31) // 32) * 4
    require((size, dib, width, height, planes, depth, compression) ==
            (len(data), 40, 640, 480, 1, 24, 0), "起動BMPの寸法・形式が不正です")
    require(offset == 54 and offset + stride * height == len(data), "BMP画素領域が不正です")
    return {"width": width, "height": height, "bits_per_pixel": depth,
            "compression": "BI_RGB", "pixel_offset": offset}


def inspect_svg(data):
    require(not re.search(rb"<!DOCTYPE|<!ENTITY", data, re.I), "SVGの外部エンティティは禁止です")
    root = ElementTree.fromstring(data)
    allowed = {"svg", "g", "rect", "path", "circle", "ellipse", "polygon", "polyline", "line"}
    for node in root.iter():
        require(node.tag.split("}")[-1] in allowed, "SVGに図形以外の要素があります")
        require(not any(re.search(r"^(?:on|href$)|url\(", key.split("}")[-1] + value, re.I)
                        or key.split("}")[-1] == "href" for key, value in node.attrib.items()),
                "SVGに外部参照またはイベントがあります")


def ffprobe_video(path):
    result = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)))
    streams = result["streams"]
    require(len(streams) == 1 and streams[0]["codec_type"] == "video", "動画以外のストリームがあります")
    stream = streams[0]
    props = {key: stream[key] for key in ("codec_name", "width", "height", "pix_fmt", "r_frame_rate", "nb_frames")}
    props["duration_seconds"] = float(result["format"]["duration"])
    props["audio_streams"] = 0
    require(props == {"codec_name": "h264", "width": 640, "height": 480, "pix_fmt": "yuv420p",
                      "r_frame_rate": "30/1", "nb_frames": "96", "duration_seconds": 3.2,
                      "audio_streams": 0}, "動画仕様が一致しません")
    return props


def read_package(path, expected):
    name = path.name
    with ZipFile(path) as archive:
        require(archive.testzip() is None, f"ZIPのCRCが一致しません {name}")
        names = archive.namelist()
        require(names == sorted(names) and len(names) == len({p.casefold() for p in names}),
                f"ZIPの順序または重複が不正です {name}")
        for entry in archive.infolist():
            p = PurePosixPath(entry.filename)
            mode = entry.external_attr >> 16
            require(not entry.is_dir() and not p.is_absolute() and
                    not {"..", "."}.intersection(p.parts) and "\\" not in entry.filename and
                    ":" not in entry.filename and not stat.S_ISLNK(mode) and not mode & 0o111,
                    f"安全な通常ファイルではありません {entry.filename}")
            require(not entry.flag_bits & 1, f"暗号化エントリーがあります {entry.filename}")
        data = {key: archive.read(key) for key in names}
    require(set(data) == set(expected), f"収録パスが一致しません {name}")
    require(all(blob == expected[key] for key, blob in data.items()),
            f"収録内容が入力と一致しません {name}")
    require(len(data) == 185, "収録件数が185件ではありません")
    return data, {name: {"sha256": digest(path.read_bytes()), "bytes": path.stat().st_size,
                         "entries": len(data)}}


def effective_settings(normal):
    from configparser import ConfigParser

    def layers(*names):
        config = ConfigParser(interpolation=None)
        for name in names:
            config.read_string(normal[name].decode("utf8"))
        return config

    global_ini = "scheme/global.ini"
    resolution = "640x480/scheme/"
    configs = {name: layers(global_ini, resolution+name+".ini" if resolution+name+".ini" in normal
                             else f"scheme/{name}.ini")
               for name in ("muxlaunch","muxapp","muxplore","muxcollect","muxhistory","muxconfig","muxinfo","muxtweakgen")}
    expected = {
        "muxlaunch": {"grid": {"column_count": "4", "row_count": "2", "location_x": "16", "location_y": "66",
                              "column_width": "152", "row_height": "174", "cell_width": "132", "cell_height": "160",
                              "cell_border_width": "3", "cell_image_padding_top": "1", "cell_text_padding_bottom": "18",
                              "cell_focus_border": "729186", "cell_focus_background_alpha": "26"}, "glyph": {"grid": "88"}},
        "muxapp": {"grid": {"column_count": "4", "row_count": "2"}},
        "muxplore": {"grid": {"column_count": "4", "row_count": "2", "current_item_label_width": "600"}, "list": {"list_default_shadow_alpha": "0"}, "footer": {"footer_background": "151515", "footer_background_alpha": "204"}},
        "muxcollect": {"grid": {"column_count": "0", "row_count": "0"}},
        "muxhistory": {"grid": {"column_count": "0", "row_count": "0"}},
        "muxconfig": {"grid": {"column_count": "0", "row_count": "0"}},
        "muxinfo": {"grid": {"column_count": "0", "row_count": "0"}},
    }
    for module in ("muxapp", "muxplore"):
        expected[module]["grid"].update(expected["muxlaunch"]["grid"])
        expected[module]["glyph"] = {"grid": "88"}
    expected["muxplore"]["grid"].update({"current_item_label_background_alpha": "0", "current_item_label_text_alpha": "0"})
    for module in ("muxlaunch", "muxapp"):
        expected[module]["list"] = {f"list_{state}_shadow_alpha": "0" for state in ("default", "focus")}
    for module in ("muxplore", "muxhistory"):
        expected[module]["navigation"] = {"spacing": "2"}
        expected[module].setdefault("glyph", {})["footer"] = "28"
    for module in ("muxplore", "muxcollect", "muxhistory"):
        expected[module]["misc"] = {"content_width": "384", "content_item_count": "7", "content_item_height": "52"}
    for module in ("muxplore", "muxcollect", "muxhistory", "muxconfig", "muxinfo"):
        expected[module].setdefault("list", {}).update({"list_focus_border_width": "2", "list_focus_indicator": "729186",
                                    "list_focus_background_alpha": "26", "list_default_indicator_alpha": "0"})
    for module in ("muxplore", "muxcollect", "muxhistory"):
        expected[module]["image_list"] = {"image_list_recolour_alpha": "0"}
        expected[module]["list"].update({"list_focus_background": "252D29", "list_focus_background_alpha": "255"})
    for module, colour in (("muxplore", "A6A8AE"), ("muxcollect", "B39B66"),
                           ("muxhistory", "A6A8AE"), ("muxtweakgen", "A6A8AE")):
        expected.setdefault(module, {}).setdefault("list", {}).update({
            f"list_{state}_glyph_recolour{suffix}": value
            for state in ("default", "focus")
            for suffix, value in (("", colour), ("_alpha", "255"))
        })
    expected["muxlaunch"]["glyph"]["footer"] = "28"
    expected["muxlaunch"]["navigation"] = {"spacing": "2"}
    for module, sections in expected.items():
        for section, items in sections.items():
            for key, value in items.items():
                require(configs[module].get(section, key) == value, f"有効値が不一致です {module}.{section}.{key}")
    common = {
        "date": {"padding_left": "112"},
        "background": {"background":"151515"}, "header": {"header_height":"44"},
        "footer": {"footer_height":"44"}, "battery": {"battery_normal":"729186","battery_low":"9C6969","battery_active":"B39B66"},
        "network": {"network_normal":"666666","network_active":"76839C"},
        "bluetooth": {"bluetooth_normal":"666666","bluetooth_active":"76839C"},
        "help": {"help_background":"202020","help_background_alpha":"255","help_border":"555555","help_border_alpha":"255",
                 "help_title":"E8E8E8","help_content":"E8E8E8","help_radius":"10"},
        "image_list": {"image_preview_recolour_alpha":"0", "image_list_recolour_alpha":"0"},
        "dialogue": {"dialogue_background":"202020","dialogue_background_alpha":"255","dialogue_border":"555555",
                     "dialogue_border_alpha":"255","dialogue_title":"E8E8E8","dialogue_content":"E8E8E8",
                     "dialogue_option":"151515","dialogue_selection":"729186","dialogue_selection_alpha":"255",
                     "dialogue_radius_main":"10","dialogue_radius_selected":"6","dialogue_dim_alpha":"128"},
        "navigation": {f"nav_{key}_{suffix}":value for key in "lr ud a b c x y z menu".split()
                       for suffix,value in (("glyph","B39B66"),("text","E8E8E8"),("glyph_recolour_alpha","255"))},
    }
    common["keyboard"] = {
        "osk_background": "151515", "osk_border": "555555", "osk_text": "E8E8E8",
        "osk_text_focus": "151515", "osk_item_background": "202020",
        "osk_item_background_focus": "729186", "osk_item_border": "555555",
        "osk_item_border_focus": "729186",
    }
    for module, config in configs.items():
        require(config.get("list", "list_default_glyph_recolour") == ("B39B66" if module == "muxcollect" else "A6A8AE"),
                f"通常行グリフ色が不一致です {module}")
        require(config.get("glyph", "footer") == "28" and config.get("navigation", "spacing") == "2",
                f"フッター寸法・余白が不一致です {module}")
        for section, values in common.items():
            for key, value in values.items():
                require(config.get(section,key) == value, f"共通有効値が不一致です {module}.{section}.{key}")
    launch_override = layers(resolution+"muxlaunch.ini")
    require(not launch_override.has_option("date", "padding_left"), "メイン画面が共通時計余白を上書きしています")
    return {"common":common, "modules":expected, "muxlaunch_date_padding_left":112}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Git管理外のビルド出力先")
    parser.add_argument("--record", type=Path, help="初回監査の台帳候補の出力先")
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)

    provenance_zip = ROOT / SOURCE_ARCHIVE
    expected_sha = (provenance_zip.parent / "SHA256SUMS").read_text(encoding="utf8").split()[0]
    require(digest(provenance_zip.read_bytes()) == expected_sha, "v0.3原本ZIPのSHA-256が一致しません")
    with ZipFile(provenance_zip) as source:
        require(source.testzip() is None, "v0.3原本ZIPのCRCが一致しません")
        original = {n.removeprefix("RETRO_materials/"): source.read(n)
                    for n in source.namelist() if not n.endswith("/")}
    require(len(original) == 149, "v0.3原本の件数が異なります")
    working_differences = {}
    for key, blob in original.items():
        expanded = (ROOT / "materials/working" / key).read_bytes()
        if expanded == blob:
            continue
        line_endings = expanded.replace(b"\r\n", b"\n") == blob.replace(b"\r\n", b"\n")
        require((key.endswith((".py", ".ini")) and line_endings) or key == "README.md",
                f"展開素材に想定外の差分があります {key}")
        working_differences[key] = "line-endings" if line_endings else "edited-history-readme"
    origin_by_hash = defaultdict(list)
    for key, blob in sorted(original.items()):
        origin_by_hash[digest(blob)].append(key)

    catalogue = json.loads((ROOT/"materials/catalogue-grid.json").read_text(encoding="utf8"))
    require(len(catalogue)==len({row["design"] for row in catalogue})==46,"Catalogue正本数が異なります")
    inventory = {}
    theme_root = ROOT / "theme/RETRO"
    bases = subprocess.check_output(["git","ls-files","-z","--","theme/RETRO"],cwd=ROOT).decode().split("\0")
    for name in filter(None, bases):
        rel = Path(name).relative_to("theme/RETRO").as_posix()
        absolute = ROOT / name
        require(absolute.is_file() and not absolute.is_symlink(), f"収録入力の種別が異なります {name}")
        inventory[rel] = (name, absolute.read_bytes())
    require(len(inventory)==114, "テーマ収録入力が114件ではありません")
    for name in DISTRIBUTION_NOTICES:
        notice = ROOT / name
        require(notice.is_file() and not notice.is_symlink(), f"配布通知が見つかりません {name}")
        require(name not in inventory, f"配布通知の収録先が重複しています {name}")
        inventory[name] = (name, notice.read_bytes())
    for row in catalogue:
        blob = (ROOT / row["source"]).read_bytes()
        require(digest(blob)==row["sha256"], "Catalogue正本ハッシュが不一致です")
        require(inspect_png(blob)==[100, 100] and blob[24:26]==bytes((8, 6)), "Catalogue PNGが100×100 RGBAではありません")
        for target in row["targets"]:
            for key in target["keys"]:
                path = f'catalogue/{target["kind"]}/grid/640x480/{key}.png'
                require(path not in inventory, f"Catalogueキーが重複しています {path}")
                inventory[path]=(row["source"],blob)
    boot_src = "materials/working/bootlogo.bmp"
    charge_src = "materials/revisions/issue-06/charge.bmp.gz"
    inventory[BOOT] = (boot_src, (ROOT / boot_src).read_bytes())
    with gzip.open(ROOT / charge_src, "rb") as source:
        inventory[CHARGE] = (charge_src, source.read(921655))
    expected = {key: value[1] for key, value in inventory.items()}
    tool = str(ROOT / "tools/package-theme.py")
    package = output / PACKAGE
    run(sys.executable, tool, "--output", str(package))
    run(sys.executable, str(ROOT / "tools/check-catalogue-grid.py"), str(package))
    normal, reports = read_package(package, expected)
    require(normal[BOOT] != normal[CHARGE], "起動BMPと充電BMPが同一です")
    copyright_notice = b"Copyright (c) 2026 enikumaah"
    for name in ("LICENSE", "NOTICE.md", "credits.txt"):
        require(copyright_notice in normal[name], f"作者表示が一致しません {name}")
    for name in ("NOTICE.md", "credits.txt"):
        require(b"ChatGPT / OpenAI Codex" in normal[name], f"制作支援の表示が見つかりません {name}")
    require(normal["LICENSE"].startswith(b"MIT License") and
            normal["LICENSE-ASSETS"].startswith(b"Attribution 4.0 International"), "ライセンス原文を確認できません")
    with TemporaryDirectory(dir=output) as second:
        path = Path(second) / PACKAGE
        run(sys.executable, tool, "--output", str(path))
        require(path.read_bytes() == package.read_bytes(), "パッケージの再ビルドがバイト一致しません")

    files=[]
    totals=Counter()
    for key,(source,blob) in sorted(inventory.items()):
        kind=PurePosixPath(key).suffix.lower()
        byte_hash=digest(blob)
        roots=origin_by_hash.get(byte_hash,[])
        require((key in DISTRIBUTION_NOTICES or kind in {".ini",".txt",".svg",".png",".bmp",".mp4"}) and
                not blob.startswith((b"MZ",b"\x7fELF",b"#!")) and not SECRET_SIGNATURE.search(blob),
                f"収録対象外の形式または秘密情報の疑いがあります {key}")
        info={"path":key,"bytes":len(blob),"sha256":byte_hash,"source":source}
        if kind==".svg":
            inspect_svg(blob)
        if kind==".png":
            info["dimensions"]=inspect_png(blob)
        if roots:
            direct=source.removeprefix("materials/working/")
            info["origin"]="v0.3"
            info["original"]=direct if direct in roots else roots[0]
        elif key == CHARGE:
            info["origin"] = "issue-06"
        elif re.fullmatch(r"glyph/header/capacity_charging_(?:[0-9]0|0|100)\.svg", key):
            require(blob == (ROOT / "docs/previews/issue-07" / PurePosixPath(key).name).read_bytes().replace(b"\r\n", b"\n"),
                    f"Issue #7の承認済み候補と一致しません {key}")
            info["origin"] = "issue-07"
        elif key == "catalogue/Application/grid/640x480/gdrivesync.png":
            info["origin"] = "issue-19-derived-from-addons-f524c4264537ad2183c8e1702ee74bbb0669de1c"
        elif key.startswith("catalogue/"):
            info["origin"]="d-22" if source.startswith("materials/revisions/d22/") else "d-17-d-19-approved-master"
        elif source.startswith("materials/revisions/"):
            info["origin"]="r-review-014"
        elif key=="glyph/header/network_normal.svg":
            info["origin"]="retro-integration"
        elif key=="640x480/image/none_box.png":
            require(byte_hash == "abec8d5c0e0940c1b1cd52bf1967ac55f2eadc6ef65b6a0b4a81f2a2f41e4619",
                    "D-28の完全透過PNGと一致しません")
            info["origin"]="retro-integration"
        elif key in DISTRIBUTION_NOTICES or key=="credits.txt":
            info["origin"]="rc-03-license-and-attribution"
        elif kind in {".ini",".txt"}:
            require("\x00" not in blob.decode("utf8"),f"テキスト形式が不正です {key}")
            info["origin"]="retro-integration"
        elif key=="image/wall/default.png":
            require(info["dimensions"] == [640, 480], "共通壁紙の寸法が不正です")
            require(byte_hash == "3c0332962675164d97316cdb700e0da6574392d773ffed30fd521ded88af69d5",
                    "承認済みの共通壁紙と一致しません")
            info["origin"]="issue-05-r02-derivative"
        elif key=="image/wall/muxlaunch.png":
            info["origin"]="r-review-003-v0.3-derivative"
        else:
            raise ValueError(f"出所不明の収録パスです {key}")
        totals[info["origin"]]+=1
        files.append(info)

    result={"packages":reports,"build_input_archive":{"path":SOURCE_ARCHIVE,"sha256":expected_sha,"entries":149,"working_differences":working_differences},
            "boot_bmp":inspect_bmp(normal[BOOT]),"charge_bmp":inspect_bmp(normal[CHARGE]),"screensaver_mp4":ffprobe_video(theme_root/"image/screensaver.mp4"),
            "origin_counts":dict(totals),"effective_settings":effective_settings(normal),
            "distribution_notices":{
                "author":"enikumaah","copyright":"Copyright (c) 2026 enikumaah",
                "production_assistance":"ChatGPT / OpenAI Codex",
                "original_code_and_configuration":"MIT",
                "original_images_video_and_documentation":"CC-BY-4.0",
                "bundled_paths":[*DISTRIBUTION_NOTICES,"credits.txt"]
            },"files":files}
    if args.record:
        args.record.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    else:
        require(json.loads(MANIFEST.read_text(encoding="utf8"))==result, "固定台帳と監査結果が一致しません")
    print("PASS: package contents, provenance, settings, media formats, and reproducibility")


if __name__ == "__main__":
    main()
