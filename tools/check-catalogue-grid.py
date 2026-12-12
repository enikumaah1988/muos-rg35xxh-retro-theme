"""Andromeda 2606.0に対応するCatalogueの静的解決テスト。"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

EXTENSIONS = ("svg", "png", "apng", "jpg", "jpeg", "webp", "qoi", "tga", "gif", "bmp", "pcx")


def resolve(names, kind, primary, alias="", *, app=False, focused=False):
    index = {p.casefold(): p for p in names}

    def find(candidates):
        for ext in EXTENSIONS:
            for candidate in candidates:
                if match := index.get(f"{candidate}.{ext}".casefold()):
                    return match
        return None

    def state(suffix):
        dim = "640x480/"
        if app and (result := find([f"app/grid/{d}{primary}{suffix}" for d in (dim, "")])):
            return result
        theme, shared = f"catalogue/{kind}/grid/", f"shared/{kind}/grid/"
        stems = [p + suffix for p in (primary, alias) if p]
        candidates = [f"{folder}{d}{name}" for folder in (theme, shared) for d in (dim, "") for name in stems]
        candidates.extend(f"{folder}{d}default{suffix}" for folder in (theme, shared) for d in (dim, ""))
        return find(candidates)

    return (state("_focused") if focused else None) or state("")


def verify(names):
    f, a = "catalogue/Folder/grid/640x480/", "catalogue/Application/grid/640x480/"
    normal = f + "Nintendo Game Boy.png"
    assert resolve(names,"Folder","nintendo game boy") == normal
    assert resolve(names,"Folder","gb","Nintendo Game Boy") == normal
    assert resolve(names,"Folder","gb","Nintendo Game Boy",focused=True) == normal
    assert resolve(names,"Folder","Unknown") == f + "default.png"
    assert resolve(names,"Application","unknown",app=True) == a + "default.png"
    assert resolve(names,"Application","portmaster",app=True) == a + "portmaster.png"
    shared = "shared/Folder/grid/Unknown.png"
    assert resolve(names | {shared},"Folder","Unknown") == shared
    svg = "shared/Folder/grid/Nintendo Game Boy.svg"
    assert resolve(names | {svg},"Folder","Nintendo Game Boy") == svg
    generic = "catalogue/Folder/grid/Nintendo Game Boy.png"
    assert resolve(names | {generic},"Folder","Nintendo Game Boy") == normal
    own = "app/grid/portmaster.png"
    own_dim = "app/grid/640x480/portmaster.png"
    own_svg = "app/grid/portmaster.svg"
    focused = "app/grid/portmaster_focused.png"
    assert resolve(names | {own,own_dim},"Application","portmaster",app=True) == own_dim
    assert resolve(names | {own_svg,own_dim},"Application","portmaster",app=True) == own_svg
    assert resolve(names | {own,focused},"Application","portmaster",app=True,focused=True) == focused
    assert resolve(names | {own},"Application","portmaster",app=True,focused=True) == own
    assert sum(p.startswith("catalogue/") for p in names) == 65
    assert all(PurePosixPath(p).parts[:1] != ("shared",) for p in names)


def verify_designs(archive, manifest):
    entries = json.loads(manifest.read_text(encoding="utf-8"))
    assert len(entries) == len({entry["design"] for entry in entries}) == 45
    names = set(archive.namelist())
    paths = set()
    for entry in entries:
        for target in entry["targets"]:
            kind = target["kind"]
            for key in target["keys"]:
                path = f"catalogue/{kind}/grid/640x480/{key}.png"
                assert path not in paths
                paths.add(path)
                for focused in (False, True):
                    assert resolve(names, kind, key, app=kind == "Application", focused=focused) == path
                assert hashlib.sha256(archive.read(path)).hexdigest() == entry["sha256"], key
    assert paths == {p for p in names if p.startswith("catalogue/")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package")
    parser.add_argument("--manifest", type=Path,
                        default=Path(__file__).resolve().parents[1] / "materials/catalogue-grid.json")
    args = parser.parse_args()
    with ZipFile(args.package) as z:
        assert z.testzip() is None
        verify(set(z.namelist()))
        verify_designs(z, args.manifest)
    print("PASS: Catalogue lookup and approved revisions")

