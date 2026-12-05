from pathlib import Path
ROOT=Path(__file__).resolve().parent
folder=ROOT/'glyph'/'header'; folder.mkdir(parents=True,exist_ok=True)
def svg(name,shape,w=80,h=42):
    (folder/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{shape}</svg>')
for charging in (False,True):
    for p in range(0,101,10):
        # Charging version reserves a transparent central area for the bolt.
        outline='<rect x="5" y="7" width="64" height="28" rx="4" fill="none" stroke="white" stroke-width="3"/><rect x="72" y="14" width="4" height="14" rx="1" fill="white"/>'
        fill=''
        if p:
            if charging:
                end=9+56*p/100
                for l,r in [(9,27),(48,65)]:
                    if end>l: fill+=f'<rect x="{l}" y="11" width="{min(end,r)-l:.2f}" height="20" rx="1" fill="white"/>'
            else: fill=f'<rect x="9" y="11" width="{56*p/100:.2f}" height="20" rx="1" fill="white"/>'
        bolt='<path d="M40 10L29 23H37L34 33L47 19H39Z" fill="white"/>' if charging else ''
        svg(('capacity_charging_' if charging else 'capacity_')+str(p),outline+fill+bolt)
for active in (False,True):
    suffix='active' if active else 'normal'
    wifi='<g fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round"><path d="M4 12Q21 -3 38 12M10 19Q21 9 32 19M16 26Q21 21 26 26"/></g><circle cx="21" cy="32" r="2.5" fill="white"/>' if active else '<g fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round"><path d="M4 12Q21 -3 38 12M16 26Q21 21 26 26"/></g><circle cx="21" cy="32" r="2.5" fill="white"/>'
    svg('network_'+suffix,wifi,42,42)
    bt='<path d="M21 4V38L32 28L10 11M21 4L32 14L10 31" fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    svg('bluetooth_'+suffix,bt,42,42)
