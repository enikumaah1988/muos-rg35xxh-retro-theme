from pathlib import Path
import shutil,zipfile,xml.etree.ElementTree as ET
import cairosvg
from PIL import Image,ImageDraw
import sys
base=Path(sys.argv[2]); shutil.copytree(sys.argv[1],base,dirs_exist_ok=True)
G,Y,R,B='#729186','#B39B66','#9C6969','#76839C'
shapes={
'folder':'<path d="M18 34h25l8 9h31v32H18z"/>',
'console':'<rect x="18" y="25" width="64" height="35" rx="5"/><path d="M30 34h40M26 50h12m24 0h12"/><rect x="26" y="67" width="48" height="17" rx="8"/><path d="M34 75h10m-5-5v10m19-5h8"/>',
'fc':'<rect x="18" y="27" width="64" height="39" rx="3"/><rect x="29" y="33" width="42" height="12"/><path d="M25 56h13m24 0h13M28 74h44"/>',
'sfc':'<rect x="19" y="24" width="62" height="40" rx="9"/><rect x="32" y="31" width="36" height="12" rx="3"/><path d="M28 54h13m18 0h13"/><rect x="25" y="70" width="50" height="17" rx="8"/><path d="M32 78h12m-6-5v10m21-5h7"/>',
'gb':'<rect x="30" y="13" width="40" height="74" rx="6"/><rect x="37" y="21" width="26" height="27" rx="2"/><path d="M37 61h13m-6-6v12m1 12h10"/><circle cx="60" cy="61" r="3"/>',
'gba':'<rect x="12" y="28" width="76" height="44" rx="15"/><rect x="32" y="34" width="36" height="31" rx="2"/><path d="M17 50h12m-6-6v12"/><circle cx="77" cy="45" r="3"/><circle cx="80" cy="55" r="3"/>',
'ds':'<rect x="19" y="12" width="62" height="36" rx="4"/><rect x="19" y="52" width="62" height="36" rx="4"/><rect x="30" y="18" width="40" height="24"/><rect x="34" y="58" width="32" height="24"/><path d="M23 70h8m-4-4v8"/>',
'ps':'<rect x="20" y="20" width="60" height="60" rx="6"/><circle cx="50" cy="46" r="19"/><path d="M28 71h12m20 0h12"/>',
'game':'<rect x="18" y="31" width="64" height="38" rx="14"/><path d="M28 50h18m-9-9v18"/><circle cx="65" cy="44" r="3"/><circle cx="73" cy="54" r="3"/>',
'chip':'<rect x="28" y="28" width="44" height="44" rx="4"/><rect x="39" y="39" width="22" height="22"/><path d="M38 18v10m12-10v10m12-10v10M38 72v10m12-10v10m12-10v10M18 38h10m-10 12h10m-10 12h10m44-24h10m-10 12h10m-10 12h10"/>',
'archive':'<rect x="23" y="35" width="54" height="44" rx="3"/><rect x="19" y="23" width="62" height="12" rx="2"/><path d="M40 49h20"/>',
'task':'<rect x="26" y="18" width="48" height="64" rx="5"/><path d="M34 36l5 5 9-10m7 7h11M34 58l5 5 9-10m7 7h11"/>',
' terminal':'<rect x="17" y="22" width="66" height="56" rx="5"/><path d="M29 37l13 13-13 13m20 0h20"/>',
'network':'<path d="M17 37q33-30 66 0M27 48q23-21 46 0M38 59q12-11 24 0"/><circle cx="50" cy="72" r="3"/>',
'power':'<path d="M50 18v31M34 28a28 28 0 1 0 32 0"/>',
'info':'<circle cx="50" cy="50" r="30"/><path d="M50 45v22"/><circle cx="50" cy="34" r="2"/>',
'settings':'<path d="M20 30h60M20 50h60M20 70h60"/><circle cx="36" cy="30" r="7" fill="#151515"/><circle cx="62" cy="50" r="7" fill="#151515"/><circle cx="43" cy="70" r="7" fill="#151515"/>',
'palette':'<circle cx="50" cy="50" r="31"/><circle cx="38" cy="38" r="5"/><circle cx="62" cy="38" r="5"/><circle cx="37" cy="60" r="5"/><path d="M58 65h20"/>',
'storage':'<rect x="24" y="20" width="52" height="60" rx="5"/><path d="M24 57h52M35 68h8m12 0h8"/>',
'clock':'<circle cx="50" cy="50" r="30"/><path d="M50 30v21l14 9"/>',
'news':'<rect x="19" y="24" width="62" height="52" rx="3"/><path d="M28 35h44M28 46h18v18H28zM55 47h17m-17 9h17m-17 9h17"/>',
'photo':'<rect x="18" y="22" width="64" height="56" rx="4"/><circle cx="62" cy="37" r="6"/><path d="M23 70l19-22 15 16 10-10 10 16"/>',
'chart':'<path d="M20 20v60h60M30 67l14-19 13 9 20-30"/>',
'reload':'<path d="M74 35a29 29 0 1 0 3 28M74 19v17H57"/>',
'star':'<path d="M50 17l10 22 24 3-17 17 4 24-21-12-21 12 4-24-17-17 24-3z"/>',
'link':'<path d="M43 58l-9 9a14 14 0 0 1-20-20l15-15a14 14 0 0 1 20 0m8 10 9-9a14 14 0 0 1 20 20L71 68a14 14 0 0 1-20 0M38 62l24-24"/>',
'warning':'<path d="M50 17l35 63H15zM50 38v18"/><circle cx="50" cy="67" r="2"/>',
'check':'<circle cx="50" cy="50" r="31"/><path d="M33 50l12 12 23-25"/>',
'close':'<circle cx="50" cy="50" r="31"/><path d="M38 38l24 24m0-24L38 62"/>'}
shapes['terminal']=shapes.pop(' terminal')
def svg(k,c='white',tile=False):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100">'+(f'<rect x="1" y="1" width="98" height="98" rx="17" fill="{c}" fill-opacity="0.15"/>' if tile else '')+f'<g fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">{shapes[k]}</g></svg>'
def write(p,s):
 p=base/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def png(p,k,c):
 p=base/p;p.parent.mkdir(parents=True,exist_ok=True);cairosvg.svg2png(bytestring=svg(k,c,True).encode(),write_to=str(p),output_width=100,output_height=100)
systems={'Nintendo NES-Famicom':('fc',R),'Nintendo SNES-SFC':('sfc',B),'Nintendo Game Boy':('gb',G),'Nintendo Game Boy Color':('gb',Y),'Nintendo Game Boy Advance':('gba',Y),'Nintendo DS':('ds',G),'Nintendo FDS':('fc',R),'Nintendo 64':('console',G),'Nintendo Virtual Boy':('console',R),'Sega Mega Drive - Genesis':('console',B),'Sega Master System':('console',R),'Sega Game Gear':('gba',B),'Sega Mega CD - Sega CD':('ps',B),'Sega 32X':('console',Y),'Sega Saturn':('ps',B),'Sega Dreamcast':('ps',Y),'NEC PC Engine':('fc',Y),'NEC PC Engine CD':('ps',Y),'NEC PC Engine SuperGrafx':('console',Y),'Sony PlayStation':('ps',B),'Playstation Portable':('gba',B),'SNK Neo Geo':('console',R),'SNK Neo Geo CD':('ps',R),'SNK Neo Geo Pocket - Color':('gba',G),'Bandai WonderSwan-Color':('gba',G),'Atari 2600':('console',Y),'Atari 5200':('console',Y),'Atari 7800':('console',Y),'Atari Lynx':('gba',Y),'Atari Jaguar':('console',R),'Arcade':('game',R),'DOS':('terminal',G),'Microsoft - MSX':('chip',B),'Sharp X68000':('chip',B),'NEC PC98':('chip',G),'default':('folder',G)}
for n,(k,c) in systems.items():png(Path('catalogue_candidates/Folder/grid')/(n+'.png'),k,c)
apps={'app':('game',G),'archive':('archive',R),'retroarch':('game',G),'portmaster':('link',Y),'task':('task',B),'terminal':('terminal',B),'ppsspp':('gba',B),'default':('game',G)}
for n,(k,c) in apps.items():png(Path('catalogue_candidates/Application/grid')/(n+'.png'),k,c)
mods={'muxconfig':{'access':'info','backup':'archive','colour':'palette','connect':'network','core':'chip','custom':'palette','general':'settings','interface':'settings','power':'power','storage':'storage','theme':'palette'},'muxinfo':{'activity':'chart','chrony':'clock','credit':'star','detail':'info','news':'news','reload':'reload','screenshot':'photo','space':'storage','tester':'game','third':'link'},'muxconnect':{'bluetooth':'link','link':'link','net_proxy':'network','netadv':'settings','network':'network','service':'chip','webcode':'terminal'},'muxoption':{'colfilter':'palette','control':'game','core':'chip','folder':'folder','governor':'settings','launch':'chart','name':'info','overlay':'photo','remconfig':'reload','retroarch':'game','search':'info','shader':'palette','storage':'storage','tag':'star','time':'clock'}}
for m, entries in mods.items():
 for n,k in entries.items():write(Path('glyph')/m/(n+'.svg'),svg(k))
# footer letters as vectors, no embedded fonts
letters={'a':'M37 65l13-30 13 30M42 54h16','b':'M40 35v30h13q15 0 10-10-2-5-10-5h-13m13 0q13 0 9-10-2-5-9-5H40','c':'M64 39q-24-13-27 11t27 11','x':'M38 36l24 28m0-28L38 64','y':'M37 36l13 15 13-15M50 51v14','z':'M37 36h26L37 64h26','menu':'M34 39h32M34 50h32M34 61h32','start':'M43 34l22 16-22 16z','lr':'M33 40l-11 10 11 10m34-20 11 10-11 10M22 50h56','ud':'M40 33l10-11 10 11m-20 34 10 11 10-11M50 22v56'}
for n,d in letters.items():write(Path('glyph/footer')/(n+'.svg'),f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="none" stroke="white" stroke-width="5"/><path d="{d}" fill="none" stroke="white" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
for k in ['info','warning','check','close']:write(Path('design_only/dialogue')/(k+'.svg'),svg(k))
# fallback art candidate only, protect shared catalogue
p=base/'catalogue_candidates/box_default.png'; im=Image.new('RGB',(210,158),'#202020'); d=ImageDraw.Draw(im); d.rounded_rectangle((65,40,145,118),radius=12,outline=G,width=3);d.line((80,79,100,79),fill=G,width=4);d.line((90,69,90,89),fill=G,width=4);d.ellipse((118,70,125,77),fill=Y);d.ellipse((127,81,134,88),fill=B);im.save(p)
# preview sheet of actual PNGs
items=list((base/'catalogue_candidates/Folder/grid').glob('*.png'))+list((base/'catalogue_candidates/Application/grid').glob('*.png'))
from PIL import ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
canvas=Image.new('RGB',(800,((len(items)+4)//5)*132),'#151515'); d=ImageDraw.Draw(canvas)
for i,p in enumerate(items):
 x=(i%5)*160;y=(i//5)*132; a=Image.open(p);canvas.paste(a,(x+30,y+3),a); n=p.stem; lines=[n[:23],n[23:46]]; 
 for j,l in enumerate(lines):d.text((x+80,y+105+j*13),l,font=f,fill='#cccccc',anchor='mt')
canvas.save(base/'catalogue_preview.png')
# keep script portable with source directory argument assumed package root
