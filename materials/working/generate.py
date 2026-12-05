from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, subprocess
ROOT=Path(__file__).resolve().parent
BG='#151515'; COLORS=['#729186','#B39B66','#9C6969','#76839C']
from PIL import ImageColor
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,s,y,size,color,spacing):
 f=ImageFont.truetype(font,size); widths=[d.textlength(c,font=f) for c in s]; x=(640-sum(widths)-spacing*(len(s)-1))/2
 for c,w in zip(s,widths):
  d.text((x,y),c,font=f,fill=color,anchor='ls'); x+=w+spacing
def frame(levels=(1,1,1,1),y=197,status=None,model=True,bg=BG):
 im=Image.new('RGB',(640,480),bg); d=ImageDraw.Draw(im); base=ImageColor.getrgb(bg)
 for i,(c,a) in enumerate(zip(COLORS,levels)):
  col=tuple(round(b+(v-b)*a) for b,v in zip(base,ImageColor.getrgb(c))); x=183+i*74; d.rounded_rectangle((x,y,x+51,y+51),radius=4,fill=col)
 if status: text(d,status,306,32,'#C0C0C0',2)
 if model: text(d,'RG35XX H',430,22,'#888888',4)
 return im
for name,im in [('bootlogo.bmp',frame()),('reboot.png',frame(status='Restarting')),('shutdown.png',frame((.45,)*4,status='Good night.')),('screensaver.png',frame((.65,)*4,y=214,model=False,bg='#080808'))]: im.save(ROOT/name)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size','640x480','-framerate','30','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(ROOT/'screensaver.mp4')],stdin=subprocess.PIPE)
frames=[]
for k in range(96):
 levels=[]
 for i in range(4):
  phase=(k/96-i/4)%1; a=.15+.85*max(0,math.sin(math.pi*phase/.25))**2 if phase<.25 else .15; levels.append(a)
 im=frame(levels,y=214,model=False,bg='#080808'); p.stdin.write(im.tobytes())
 if k%3==0: frames.append(im)
p.stdin.close(); assert p.wait()==0
frames[0].save(ROOT/'screensaver_preview.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)
icons={'explore':'<rect x="23" y="34" width="54" height="32" rx="11"/><path d="M30 50h16m-8-8v16"/><circle cx="62" cy="44" r="2"/><circle cx="70" cy="54" r="2"/>','collection':'<path d="M50 24l8 17 19 3-14 14 3 19-16-9-17 9 3-19-14-14 19-3Z"/>','history':'<circle cx="50" cy="50" r="24"/><path d="M50 34v17l12 7"/>','apps':''.join(f'<rect x="{26+i%2*27}" y="{26+i//2*27}" width="19" height="19" rx="3"/>' for i in range(4)),'info':'<circle cx="50" cy="50" r="24"/><path d="M50 48v15"/><circle cx="50" cy="37" r="1.5"/>','config':'<path d="M26 32h48M26 50h48M26 68h48"/><circle cx="39" cy="32" r="6" fill="{base}"/><circle cx="61" cy="50" r="6" fill="{base}"/><circle cx="45" cy="68" r="6" fill="{base}"/>','reboot':'<path d="M69 36A22 22 0 1 0 72 58M69 24v14H55"/>','shutdown':'<path d="M50 25v24M36 33A23 23 0 1 0 64 33"/>'}
folder=ROOT/'glyph'/'muxlaunch'; folder.mkdir(parents=True,exist_ok=True)
for (name,shape),c in zip(icons.items(),[COLORS[i] for i in [0,1,2,3,3,0,1,2]]):
 base=tuple(round(b+(v-b)*.14) for b,v in zip(ImageColor.getrgb(BG),ImageColor.getrgb(c))); base='#%02x%02x%02x'%base
 (folder/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><rect x="1" y="1" width="98" height="98" rx="17" fill="{base}"/><g fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{shape.replace("{base}",base)}</g></svg>')
wall=ROOT/'image'/'wall'; wall.mkdir(parents=True,exist_ok=True)
im=Image.new('RGB',(640,480),BG); d=ImageDraw.Draw(im)
for i,c in enumerate(COLORS): d.rounded_rectangle((28+i*20,30,40+i*20,42),radius=1,fill=c)
im.save(wall/'muxlaunch.png')
