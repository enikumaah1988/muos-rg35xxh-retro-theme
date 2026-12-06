"""Andromedaの矩形領域と通常PNGのフィット計算を静的に確認する。"""
from fractions import Fraction


def fit_png(width, height, scale=35, box_height=388):
    ratio = min(Fraction(640 * scale // 100, width), Fraction(box_height, height))
    w, h = int(width * ratio), int(height * ratio)
    return (640 - w, 46 + (box_height - h) // 2, w, h)


def no_art(align):
    return (384, 46 if align == "initial-top-right" else 176, 256, 128)


def verify():
    for size in ((135,300),(240,240),(320,160)):
        x,y,w,h = fit_png(*size)
        assert x>=384 and x+w==640
        assert 46<=y and y+h<=434
        assert abs((y+h/2)-240)<=1
        assert abs(w*size[1]-h*size[0])<=max(size)
    assert no_art("initial-top-right")==(384,46,256,128)
    assert no_art("right-mid")==(384,176,256,128)


if __name__=="__main__":
    verify()
    print("PASS: raster layout and fallback hypotheses")

