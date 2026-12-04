import math,random
random.seed(3)
FONTS='<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Jost:wght@500;600&family=Pinyon+Script&display=block" rel="stylesheet">'
RUBY='#7a1027';RUBYD='#560a1b';GOLD='#b8913f';PAPER='#fbf4ec';BLUSH='#f3e3d8'
def seal():
    pts=[]
    for k in range(48):
        a=k/48*2*math.pi; r=46+random.uniform(-.8,1)+(1.6 if k%6==0 else 0)
        pts.append(f"{50+r*math.cos(a):.1f},{50+r*math.sin(a):.1f}")
    return f'''<svg viewBox="0 0 100 100" class="seal"><polygon points="{' '.join(pts)}" fill="{RUBY}"/>
<circle cx="50" cy="50" r="35" fill="none" stroke="{RUBYD}" stroke-width="2.6"/>
<text x="50" y="66" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="600" font-size="44" fill="{GOLD}">M</text></svg>'''
# art-deco fan corner
def fan(c):
    rays=''.join(f'<line x1="6" y1="6" x2="{6+52*math.cos(a):.1f}" y2="{6+52*math.sin(a):.1f}" stroke="{c}" stroke-width=".9"/>' for a in [i*math.pi/2/8 for i in range(1,8)])
    return f'''<svg viewBox="0 0 70 70"><path d="M6 64V6H64" fill="none" stroke="{c}" stroke-width="2.2"/>
<path d="M6 58A52 52 0 0 1 58 6" fill="none" stroke="{c}" stroke-width="1.2"/><path d="M6 40A34 34 0 0 1 40 6" fill="none" stroke="{c}" stroke-width="1.2"/>{rays}
<circle cx="6" cy="6" r="4" fill="{c}"/></svg>'''
corn=''.join(f'<div class="cn" style="{p}">{fan(GOLD)}</div>' for p in ['left:24mm;top:24mm','right:24mm;top:24mm;transform:scaleX(-1)','left:24mm;bottom:24mm;transform:scaleY(-1)','right:24mm;bottom:24mm;transform:scale(-1,-1)'])
html=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
@page{{size:297mm 420mm;margin:0}}body{{margin:0}}
.b{{width:297mm;height:420mm;position:relative;overflow:hidden;background:{PAPER};text-align:center}}
.r1{{position:absolute;inset:0;border:13mm solid {RUBY}}}
.r2{{position:absolute;inset:17mm;border:.9mm solid {GOLD}}}
.r3{{position:absolute;inset:20mm;border:.35mm solid {GOLD}}}
.cn{{position:absolute;width:34mm;height:34mm}}.cn svg{{width:100%;height:100%}}
.arch{{position:absolute;left:46mm;top:56mm;width:205mm;height:318mm}}
.in{{position:absolute;left:0;right:0;top:80mm;bottom:52mm;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.seal{{width:44mm;height:44mm}}
.cel{{font:italic 500 40pt 'Playfair Display';color:{RUBYD};margin-top:18mm}}
.str{{font:600 15pt Jost;letter-spacing:11pt;color:{GOLD};margin-top:5mm;padding-left:11pt}}
.nm{{font:400 128pt 'Pinyon Script';color:{RUBY};line-height:1.15;margin-top:3mm}}
.orn{{width:130mm;margin:6mm 0 7mm}}
.tog{{font:italic 500 42pt 'Playfair Display';color:{RUBYD}}}
</style></head><body><div class="b">
<div class="r1"></div><div class="r2"></div><div class="r3"></div>{corn}
<svg class="arch" viewBox="0 0 205 318"><path d="M4 314V102A98.5 98.5 0 0 1 201 102V314Z" fill="{BLUSH}" stroke="{GOLD}" stroke-width=".9"/>
<path d="M10 308V104A92.5 92.5 0 0 1 195 104V308Z" fill="none" stroke="{GOLD}" stroke-width=".35"/></svg>
<div class="in">{seal()}
<div class="cel">Celebrating</div>
<div class="str">A STRONGER</div>
<div class="nm">Moitrayee</div>
<svg class="orn" viewBox="0 0 260 20"><path d="M6 10H108M152 10H254" stroke="{GOLD}" stroke-width="1.2"/><path d="M130 1L139 10L130 19L121 10Z" fill="{GOLD}"/><path d="M130 6L134 10L130 14L126 10Z" fill="{PAPER}"/><circle cx="114" cy="10" r="2.4" fill="{GOLD}"/><circle cx="146" cy="10" r="2.4" fill="{GOLD}"/></svg>
<div class="tog">together</div>
</div></div></body></html>'''
open('message-board.html','w').write(html)
