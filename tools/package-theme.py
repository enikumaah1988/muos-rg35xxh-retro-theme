"""RETROの検証用パッケージを組み立てる。"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


BOOT_SHA256 = "6a5d1f20097c9ca248272152fec0d589d45ce251091a23aed7986ff279e0d22d"
DISTRIBUTION_NOTICES = ("LICENSE", "LICENSE-ASSETS", "NOTICE.md")
REQUIRED = (
    "name.txt", "version.txt", "credits.txt", "scheme/global.ini",
    "640x480/scheme/muxlaunch.ini", "640x480/scheme/muxapp.ini",
    "640x480/scheme/muxplore.ini", "640x480/scheme/muxcollect.ini",
    "640x480/scheme/muxhistory.ini", "image/wall/muxlaunch.png",
    "image/reboot.png", "image/shutdown.png", "image/screensaver.mp4",
)


def catalogue_grid(root):
    manifest = root / "materials" / "catalogue-grid.json"
    entries = json.loads(manifest.read_text(encoding="utf-8"))
    files = {}
    for entry in entries:
        kind = entry["kind"]
        source = root / entry["source"]
        if kind not in {"Folder", "Application"} or source.parent != root / "materials" / "working" / "catalogue_candidates" / kind / "grid":
            raise ValueError("Catalogue素材のパスが不正です")
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError(f"Catalogue素材の照合に失敗しました {source.name}")
        if revision := entry.get("revision"):
            override = root / revision["source"]
            approved_dir = root / "materials" / "revisions" / "r-review-014"
            if override.parent != approved_dir or override.suffix != ".png" or override.is_symlink():
                raise ValueError("Catalogue改訂のパスが不正です")
            data = override.read_bytes()
            if hashlib.sha256(data).hexdigest() != revision["sha256"]:
                raise ValueError(f"Catalogue改訂素材の照合に失敗しました {override.name}")
        for key in entry["keys"]:
            if not key or any(c in key for c in "/\\:") or key in {".", ".."}:
                raise ValueError(f"Catalogueのキーが不正です {key}")
            target = f"catalogue/{kind}/grid/640x480/{key}.png"
            if target.casefold() in {name.casefold() for name in files}:
                raise ValueError(f"Catalogueのキーが重複しています {target}")
            files[target] = data
    return files


def build(theme, bootlogo, output):
    for relative in REQUIRED:
        if not (theme / relative).is_file():
            raise ValueError(f"必須ファイルが見つかりません {relative}")
    if (theme / "version.txt").read_text(encoding="utf-8").strip() != "2606.0":
        raise ValueError("Andromeda 2606.0用のテーマが必要です")
    files = {}
    for path in sorted(theme.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"シンボリックリンクは収録できません {path.relative_to(theme)}")
        if not path.is_file():
            continue
        relative = path.relative_to(theme)
        allowed = (
            relative.as_posix() in {"version.txt", "name.txt", "credits.txt"}
            or (len(relative.parts) > 1 and relative.parts[0] in {"glyph", "image", "scheme"})
            or relative.parts[:2] == ("640x480", "scheme")
            or relative.as_posix() == "640x480/image/none_box.png"
        )
        if not allowed or path.stem.lower() in {"bootlogo", "battery_charge", "charge"}:
            raise ValueError(f"試作に含められないファイルです {relative}")
        files[relative.as_posix()] = path.read_bytes()
    root = theme.parents[1]
    for name in DISTRIBUTION_NOTICES:
        notice = root / name
        if notice.is_symlink() or not notice.is_file():
            raise ValueError(f"必須の配布通知が見つかりません {name}")
        files[name] = notice.read_bytes()
    files.update(catalogue_grid(root))
    if bootlogo:
        data = bootlogo.read_bytes()
        if hashlib.sha256(data).hexdigest() != BOOT_SHA256:
            raise ValueError("RETRO v0.3原本の起動BMPとハッシュが一致しません")
        if data[:2] != b"BM" or struct.unpack_from("<ii", data, 18) != (640, 480):
            raise ValueError("起動BMPの寸法が640×480ではありません")
        files["640x480/image/bootlogo.bmp"] = data
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        package = Path(temp) / output.name
        with ZipFile(package, "w") as archive:
            for name, data in sorted(files.items()):
                archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
        with ZipFile(package) as archive:
            if archive.testzip() is not None:
                raise ValueError("パッケージの整合性検証に失敗しました")
        package.replace(output)


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bootlogo", type=Path, help="照合済みのv0.3起動BMP")
    parser.add_argument("--output", type=Path, help="検証パッケージの出力先")
    args = parser.parse_args()
    default = "RETRO-with-boot.muxthm" if args.bootlogo else "RETRO.muxthm"
    build(root / "theme" / "RETRO", args.bootlogo, args.output or root / "dist" / default)


if __name__ == "__main__":
    main()

