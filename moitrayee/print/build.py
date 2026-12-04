import random
random.seed(7)
FONTS='<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Jost:wght@400;500;600&family=Pinyon+Script&display=block" rel="stylesheet">'
def seal(size,uid):
    pts=[]
    import math
    for k in range(48):
        a=k/48*2*math.pi; r=46+random.uniform(-1.8,2.2)+ (2.5 if k%7==0 else 0)
        pts.append(f"{50+r*math.cos(a):.1f},{50+r*math.sin(a):.1f}")
    return f'''<svg viewBox="0 0 100 100" width="{size}" height="{size}" class="seal"><defs>
<radialGradient id="w{uid}" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#b3283f"/><stop offset=".55" stop-color="#7d1027"/><stop offset="1" stop-color="#4a0715"/></radialGradient>
<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e2a8"/><stop offset=".5" stop-color="#c79a46"/><stop offset="1" stop-color="#f2d995"/></linearGradient></defs>
<polygon points="{' '.join(pts)}" fill="url(#w{uid})"/>
<circle cx="50" cy="50" r="35" fill="none" stroke="#5a0a1c" stroke-width="2.4" opacity=".7"/>
<circle cx="50" cy="50" r="33.6" fill="none" stroke="#c44a62" stroke-width=".8" opacity=".55"/>
<text x="50" y="66" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="600" font-size="44" fill="url(#g{uid})">M</text></svg>'''
def sparkles(n,w,h,cols=('#fff6dc','#f3d68f','#ffffff'),rmax=1.0,star=0.08):
    s=[]
    for _ in range(n):
        x,y=random.uniform(0,w),random.uniform(0,h); c=random.choice(cols); r=random.uniform(.15,rmax)
        if random.random()<star:
            L=r*4; s.append(f'<path d="M{x} {y-L}Q{x} {y} {x+L} {y}Q{x} {y} {x} {y+L}Q{x} {y} {x-L} {y}Q{x} {y} {x} {y-L}Z" fill="{c}" opacity="{random.uniform(.6,1):.2f}"/>')
        else: s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}" opacity="{random.uniform(.35,.95):.2f}"/>')
    return f'<svg class="spk" viewBox="0 0 {w} {h}" preserveAspectRatio="none">{"".join(s)}</svg>'
GOLDTXT="background:linear-gradient(100deg,#9c7432 0%,#f3dc9a 30%,#c99a45 50%,#fbe9b4 70%,#a77d36 100%);-webkit-background-clip:text;background-clip:text;color:transparent;"

# ---------- place cards: flat 100x140mm, fold at 70mm; 4 per A4 ----------
people=[('Moitrayee','Guest of honour'),('Meenu',''),('Henu',''),('Sneha',''),('Meetu',''),('Rajni',''),('Kaustubh','Host')]
def face(name,tag,uid):
    return f'''<div class="face">{sparkles(90,100,70,cols=('#d9b45f','#c99a45','#e8c983'),rmax=.45,star=.1)}
<div class="frame"></div><div class="frame2"></div>
<div class="sealwrap">{seal(64,uid)}</div>
<div class="nm">{name}</div>
<div class="tag">{tag or '&nbsp;'}</div>
<div class="ev">An evening of scent &amp; sparkle</div></div>'''
cards=[]
for i,(n,t) in enumerate(people):
    cards.append(f'<div class="card"><div class="half top">{face(n,t,f"a{i}")}</div><div class="half">{face(n,t,f"b{i}")}</div></div>')
pages=[cards[i:i+4] for i in range(0,len(cards),4)]
html=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
@page{{size:A4;margin:0}}body{{margin:0}}
.sheet{{width:210mm;height:297mm;display:grid;grid-template-columns:100mm 100mm;grid-template-rows:140mm 140mm;gap:0;justify-content:center;align-content:center;page-break-after:always;position:relative}}
.card{{width:100mm;height:140mm;position:relative;outline:.2mm dashed #d8c7b8}}
.half{{height:70mm;position:relative;overflow:hidden}}
.top{{transform:rotate(180deg)}}
.card:after{{content:"";position:absolute;left:0;right:0;top:70mm;border-top:.2mm dotted #c9a45c}}
.face{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#fff9f3,#f7e8df 70%,#f1ddd2);text-align:center}}
.spk{{position:absolute;inset:0;width:100%;height:100%}}
.frame{{position:absolute;inset:3.2mm;border:.45mm solid #c9a45c}}
.frame2{{position:absolute;inset:4.4mm;border:.15mm solid #dcc08a}}
.sealwrap{{position:absolute;left:50%;top:6.5mm;transform:translateX(-50%);width:17mm;height:17mm}}
.seal{{width:17mm;height:17mm;filter:drop-shadow(0 .4mm .5mm rgba(60,0,15,.35))}}
.nm{{position:absolute;left:0;right:0;top:24mm;font:400 34pt 'Pinyon Script';color:#7d1027;line-height:1.15}}
.tag{{position:absolute;left:0;right:0;top:45mm;font:600 6.8pt Jost;letter-spacing:2.2pt;text-transform:uppercase;{GOLDTXT}}}
.ev{{position:absolute;left:0;right:0;bottom:8.5mm;font:italic 500 8.5pt 'Playfair Display';color:#8b5b66}}
.ev:before,.ev:after{{content:"✦";font-style:normal;color:#c9a45c;font-size:6pt;margin:0 2mm;vertical-align:1px}}
</style></head><body>{"".join('<div class="sheet">'+"".join(p)+'</div>' for p in pages)}</body></html>'''
open('place-cards.html','w').write(html)

# ---------- welcome board: A3 portrait ----------
board=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
@page{{size:297mm 420mm;margin:0}}body{{margin:0}}
.b{{width:297mm;height:420mm;position:relative;overflow:hidden;text-align:center;
background:radial-gradient(ellipse at 50% 38%,rgba(190,40,70,.55),rgba(0,0,0,0) 62%),
repeating-linear-gradient(90deg,rgba(0,0,0,.28) 0 6mm,rgba(255,255,255,.03) 11mm,rgba(0,0,0,.22) 17mm),
linear-gradient(#5e0a20,#3a0514 60%,#22020b)}}
.spk{{position:absolute;inset:0;width:100%;height:100%}}
.f1{{position:absolute;inset:12mm;border:1.4mm solid transparent;border-image:linear-gradient(135deg,#9c7432,#f6e2a8,#b98a3e,#fbe9b4,#9c7432) 1}}
.f2{{position:absolute;inset:17mm;border:.4mm solid #d9b45f;opacity:.85}}
.c{{position:absolute;width:26mm;height:26mm}}
.c svg{{width:100%;height:100%}}
.in{{position:absolute;inset:30mm 26mm 26mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between}}
.grp{{display:flex;flex-direction:column;align-items:center}}
.k{{font:600 13pt Jost;letter-spacing:9pt;color:#e8c983;margin-top:6mm;text-transform:uppercase}}
.aeo{{font:italic 500 34pt 'Playfair Display';color:#fbf1e6;margin-top:12mm}}
.ss{{font:400 104pt 'Pinyon Script';line-height:1.05;margin-top:-2mm;{GOLDTXT}filter:drop-shadow(0 1mm 1.5mm rgba(0,0,0,.45))}}
.orn{{margin:6mm 0 5mm;width:120mm}}
.cel{{font:600 12pt Jost;letter-spacing:6pt;color:#f3e6d8;text-transform:uppercase}}
.asm{{font:400 62pt 'Pinyon Script';margin-top:2mm;line-height:1.1;{GOLDTXT}}}
.acts{{display:flex;gap:16mm}}
.act{{width:96mm;padding:10mm 4mm 9mm;border:.4mm solid rgba(217,180,95,.7);border-radius:46mm 46mm 3mm 3mm;background:rgba(30,2,10,.35)}}
.act svg{{width:28mm;height:28mm}}
.act b{{display:block;font:500 21pt 'Playfair Display';color:#fbf1e6;margin-top:3mm}}
.act span{{display:block;font:italic 500 13pt 'Playfair Display';color:#e8c983;margin-top:1.5mm}}
.glad{{font:400 44pt 'Pinyon Script';color:#f3e6d8}}
.when{{font:600 14pt Jost;letter-spacing:5pt;color:#f3e6d8;text-transform:uppercase}}
.where{{font:italic 500 22pt 'Playfair Display';color:#e8c983;margin-top:2.5mm}}
.sealb{{margin-top:7mm;width:34mm;height:34mm}}.sealb .seal{{width:34mm;height:34mm;filter:drop-shadow(0 1mm 1.5mm rgba(0,0,0,.6))}}
</style></head><body><div class="b">
{sparkles(1400,297,420,rmax=.75,star=.06)}
<div class="f1"></div><div class="f2"></div>
{''.join(f'<div class="c" style="{p}"><svg viewBox="0 0 40 40"><path d="M4 36V14Q4 4 14 4H36" fill="none" stroke="#e2c27a" stroke-width="1.4"/><path d="M9 36V18Q9 9 18 9H36" fill="none" stroke="#e2c27a" stroke-width=".6"/><circle cx="14" cy="14" r="2.2" fill="#f3dc9a"/><path d="M22 4q4 6 0 10q-4-4 0-10z" fill="#e2c27a"/><path d="M4 22q6 4 10 0q-4-4-10 0z" fill="#e2c27a"/></svg></div>' for p in ['left:15mm;top:15mm','right:15mm;top:15mm;transform:scaleX(-1)','left:15mm;bottom:15mm;transform:scaleY(-1)','right:15mm;bottom:15mm;transform:scale(-1,-1)'])}
<div class="in">
<div class="grp"><div class="k">Welcome to</div>
<div class="aeo">An evening of</div>
<div class="ss">Scent &amp; Sparkle</div>
<svg class="orn" viewBox="0 0 240 20"><path d="M10 10H100M140 10H230" stroke="#d9b45f" stroke-width="1"/><path d="M120 2L127 10L120 18L113 10Z" fill="#f3dc9a"/><circle cx="104" cy="10" r="2" fill="#d9b45f"/><circle cx="136" cy="10" r="2" fill="#d9b45f"/></svg>
<div class="cel">Celebrating</div>
<div class="asm">A Stronger Moitrayee</div></div>
<div class="acts">
 <div class="act"><svg viewBox="0 0 60 60"><path d="M24 8h12v8h-12z" fill="#e2c27a"/><path d="M27 16h6v5h-6z" fill="#c99a45"/><path d="M30 54C14 44 8 36 12 28c3-6 11-6 18 0c7-6 15-6 18 0c4 8-2 16-18 26z" fill="none" stroke="#f3dc9a" stroke-width="2"/><path d="M30 46C20 40 17 35 19 31c2-3 6-3 11 1c5-4 9-4 11-1c2 4-1 9-11 15z" fill="rgba(243,185,196,.55)"/></svg><b>Perfume-making</b><span>create your own signature scent</span></div>
 <div class="act"><svg viewBox="0 0 60 60"><path d="M30 6l4 14 14 4-14 4-4 14-4-14-14-4 14-4z" fill="#f3dc9a"/><path d="M46 36l2 6 6 2-6 2-2 6-2-6-6-2 6-2z" fill="#e2c27a"/><path d="M14 38l1.5 4.5 4.5 1.5-4.5 1.5L14 50l-1.5-4.5L8 44l4.5-1.5z" fill="#f3b9c4"/></svg><b>Face glitter bar</b><span>a little sparkle for everyone</span></div>
</div>
<div class="glad">So glad you’re here</div>
<div class="grp"><div class="when">Saturday · 5 December 2026 · 5 pm</div>
<div class="where">Bastian Garden City</div>
<div class="sealb">{seal(130,'B')}</div></div>
</div></div></body></html>'''
open('welcome-board.html','w').write(board)
