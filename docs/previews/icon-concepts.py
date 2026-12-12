"""既存の配色と枠を使ったレビュー専用の図柄。商標やロゴを含めない。"""
from PIL import Image,ImageDraw

def concept(key,source):
    original=source.convert("RGBA")
    counts=original.getcolors(100000)
    palette=[(n,p) for n,p in counts if p[3]==255 and max(p[:3])-min(p[:3])>10]
    _,accent=max(palette,key=lambda item:item[0])
    _,bg=max((n,p) for n,p in counts if 0<p[3]<128)
    w=original.width
    original=Image.new("RGBA",original.size)
    d=ImageDraw.Draw(original)
    d.rounded_rectangle((1,1,w-2,w-2),radius=round(w*.18),fill=bg)
    def box(x,y,x2,y2,r=4):
        d.rounded_rectangle(tuple(round(v*w/100) for v in (x,y,x2,y2)),radius=round(r*w/100),outline=accent,width=max(2,round(w*3/100)))
    def line(*points):
        d.line([(round(x*w/100),round(y*w/100)) for x,y in points],fill=accent,width=max(2,round(w*3/100)),joint="curve")
    def dot(x,y,r=3):
        d.ellipse(tuple(round(v*w/100) for v in (x-r,y-r,x+r,y+r)),outline=accent,width=max(2,round(w*3/100)))
    if key=='fc':
        box(20,36,80,66);box(34,27,66,46);line((29,54),(70,54));dot(68,60,2)
    elif key=='sfc':
        box(19,33,81,66,11);box(33,41,67,58,3);line((25,57),(31,57));line((70,57),(76,57))
    elif key in ('gb','gbc','gba'):
        if key=='gba':
            box(17,29,83,71,12);box(37,39,63,60);dot(72,49);dot(73,60,2);line((23,50),(32,50));line((27,45),(27,55))
        else:
            box(29,19,71,81,9 if key=='gbc' else 5)
            box(35,26,65,50,5 if key=='gbc' else 1)
            line((36,61),(46,61));line((41,56),(41,66));dot(59,59);dot(55,68,2)
            if key=='gbc':line((36,73),(61,73))
            else:line((55,73),(62,78))
    elif key=='ps':
        box(19,31,81,69,6);dot(52,49,14);dot(28,52,3);line((31,64),(68,64))
    elif key=='md':
        box(19,37,81,66,8);dot(50,44,16);line((40,42),(60,42));box(27,57,35,62,1)
    elif key=='pce':
        box(22,31,78,69,8);box(29,37,62,54,2);line((29,59),(68,59));dot(69,43,3)
    elif key=='n64':
        box(19,38,81,66,12);box(39,28,61,50,3);dot(30,59,3);dot(50,59,3);dot(70,59,3)
    elif key=='portmaster':
        box(20,33,80,68);box(36,24,64,36);line((21,48),(80,48));box(44,45,56,53,1)
    elif key=='retroarch':
        box(21,25,79,63,5);line((44,64),(44,73),(58,73));line((33,45),(45,45));line((39,39),(39,51));dot(61,43);dot(67,50,2)
    elif key=='ppsspp':
        box(14,33,86,68,15);box(32,39,68,61);line((19,51),(28,51));line((23,46),(23,56));dot(76,46);dot(78,56,2)
    else:
        box(21,26,79,73);line((22,36),(78,36));line((31,46),(40,52),(31,58));line((46,59),(62,59))
    return original

