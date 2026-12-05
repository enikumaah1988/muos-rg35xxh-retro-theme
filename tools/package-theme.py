"""RETROのテーマツリーをZIP形式のmuxthmに梱包する。"""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    theme = root / "theme" / "RETRO"
    output = root / "dist" / "RETRO.muxthm"
    files = sorted(path for path in theme.rglob("*") if path.is_file())
    if not (theme / "version.txt").is_file():
        raise SystemExit("テーマのバージョン定義が見つかりません")
    required = (
        "640x480/scheme/muxlaunch.ini", "640x480/scheme/muxapp.ini",
        "640x480/scheme/muxplore.ini", "640x480/scheme/muxcollect.ini",
        "640x480/scheme/muxhistory.ini", "scheme/global.ini",
        "image/wall/muxlaunch.png", "image/screensaver.mp4",
    )
    for relative in required:
        if not (theme / relative).is_file():
            raise SystemExit(f"必須ファイルが見つかりません: {relative}")
    for path in files:
        relative = path.relative_to(theme)
        if (
            path.is_symlink()
            or not path.resolve().is_relative_to(theme.resolve())
            or (
                relative.parts[0] not in {"version.txt", "name.txt", "credits.txt", "glyph", "image", "scheme"}
                and relative.parts[:2] != ("640x480", "scheme")
            )
            or path.name.lower() in {"bootlogo.bmp", "bootlogo.png"}
        ):
            raise SystemExit(f"試作に含められないファイルです: {relative}")
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(theme).as_posix())
    print(output)


if __name__ == "__main__":
    main()
