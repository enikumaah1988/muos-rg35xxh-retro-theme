"""Andromeda 2606.0の通常画像・内容サイズ付きパディングを静的にモデル化する。"""
from fractions import Fraction

DIVISORS = (50, 100, 200, 400, 600, 800)
SCREEN_W = 640
BOX_Y = 46
BOX_H = 388


def padding(value, divisor_index):
    divisor = DIVISORS[divisor_index] if 0 <= divisor_index < len(DIVISORS) else 400
    return BOX_H * value // divisor


def layout(w, h, pad, *, top=False):
    # LV_SIZE_CONTENT: 自己寸法＋両側padding。描画側は左上paddingだけ進めて描く。
    obj_w, obj_h = w + 2 * pad, h + 2 * pad
    x = SCREEN_W - obj_w
    y = BOX_Y if top else BOX_Y + BOX_H // 2 - obj_h // 2
    return {"object_xywh": (x,y,obj_w,obj_h), "image_xywh": (x+pad,y+pad,w,h)}


def fit(width, height, value=17, divisor_index=3, scale=35):
    # 上限はpaddingを引く前に決まる。
    ratio = min(Fraction(SCREEN_W * scale // 100,width), Fraction(BOX_H,height))
    return layout(int(width*ratio),int(height*ratio),padding(value,divisor_index))


def verify():
    assert padding(17,3)==16 and padding(0,3)==0
    for w,h in ((135,300),(240,240),(320,160),(32,512),(1024,48),(160,240)):
        old=fit(w,h,0)["image_xywh"]
        x,y,iw,ih=fit(w,h)["image_xywh"]
        assert (x,y,iw,ih)==(old[0]-16,old[1],old[2],old[3])
        assert x>=384 and x+iw==624
        assert 46<=y and y+ih<=434
        assert abs(iw*h-ih*w)<=max(w,h)
    assert fit(135,300)["image_xywh"]==(450,46,174,388)
    assert fit(240,240)["image_xywh"]==(400,128,224,224)
    assert fit(320,160)["image_xywh"]==(400,184,224,112)
    assert fit(135,300,scale=25)["image_xywh"]==(464,63,160,355)
    assert layout(256,128,16)["image_xywh"]==(368,176,256,128)
    assert layout(256,128,0,top=True)["image_xywh"]==(384,46,256,128)


if __name__=="__main__":
    verify()
    print("PASS: padding 16px, aspect ratio, unchanged vertical fit, fallback bounds")

