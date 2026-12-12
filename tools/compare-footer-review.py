from pathlib import Path
import argparse
import json
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser()
parser.add_argument("--previews", type=Path, required=True)
parser.add_argument("--font", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)

labels = ("開く", "戻る", "オプション", "コレクション登録", "その他")
buttons = ("A", "B", "X", "Y", "menu")
observed_icons = (20, 115, 210, 365, 580)
observed_text = (63, 158, 253, 408, 623)
variants = {"baseline": (5, 33), "A": (2, 33), "B": (5, 28), "C": (2, 28), "C-device-33": (2, 33)}
body_font = ImageFont.truetype(str(args.font), 20)
button_font = ImageFont.truetype(str(args.font), 14)
measurements = {}

def draw_footer(draw, spacing, size):
    for i, (key, label) in enumerate(zip(buttons, labels)):
        spacing_delta = spacing - 5
        size_delta = size - 33
        x = observed_icons[i] + (2 * i + 1) * spacing_delta + i * size_delta
        label_x = observed_text[i] + (2 * i + 1) * spacing_delta + (i + 1) * size_delta
        mid = x + size // 2
        top = 458 - size // 2
        draw.ellipse((x, top, x + size - 1, top + size - 1), outline="#b39b66", width=2)
        if key == "menu":
            for y in (453, 458, 463):
                draw.line((mid - 6, y, mid + 6, y), fill="#b39b66", width=1)
        else:
            draw.text((mid, 458), key, font=button_font, fill="#b39b66", anchor="mm")
        draw.text((label_x, 458), label, font=body_font, fill="#e8e8e8", anchor="lm")
    return label_x + round(body_font.getlength(labels[-1]))

screens = {"R04": "R04-game-list.png", "R06": "R06-history.png"}
for screen, source in screens.items():
    with Image.open(args.previews / source) as input_image:
        assert input_image.size == (640, 480)
        input_image = input_image.convert("RGB")
        for name, (spacing, size) in variants.items():
            frame = input_image.copy()
            # 実機画像を転用せず、公開済みダミー画面に実測位置を再現する。
            draw = ImageDraw.Draw(frame)
            draw.rectangle((0, 436, 639, 479), fill="#151515")
            end = draw_footer(draw, spacing, size)
            frame.save(args.output / f"{screen}-footer-{name}.png", optimize=True)
            measurements[name] = {"spacing": spacing, "glyph_px": size, "end_exclusive": end, "right_margin": 640 - end}

assert measurements["A"]["right_margin"] < 0 and measurements["B"]["right_margin"] < 0
assert measurements["C"]["right_margin"] > 0 and measurements["C-device-33"] == measurements["A"]
(args.output / "measurements.json").write_text(json.dumps(measurements, indent=2) + "\n", encoding="utf-8")
