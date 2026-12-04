from common import *
# ===== shared bits =====
ORN='<svg class="orn" viewBox="0 0 240 20"><path d="M10 10H100M140 10H230" stroke="#c9a45c" stroke-width="1"/><path d="M120 2L127 10L120 18L113 10Z" fill="#d9b45f"/><circle cx="104" cy="10" r="2" fill="#c9a45c"/><circle cx="136" cy="10" r="2" fill="#c9a45c"/></svg>'
CORNER='<svg viewBox="0 0 40 40"><path d="M4 36V14Q4 4 14 4H36" fill="none" stroke="{c}" stroke-width="1.4"/><path d="M9 36V18Q9 9 18 9H36" fill="none" stroke="{c}" stroke-width=".6"/><circle cx="14" cy="14" r="2.2" fill="{c}"/><path d="M22 4q4 6 0 10q-4-4 0-10z" fill="{c}"/><path d="M4 22q6 4 10 0q-4-4-10 0z" fill="{c}"/></svg>'
def corners(size,inset,c):
    pos=[f'left:{inset};top:{inset}',f'right:{inset};top:{inset};transform:scaleX(-1)',f'left:{inset};bottom:{inset};transform:scaleY(-1)',f'right:{inset};bottom:{inset};transform:scale(-1,-1)']
    return ''.join(f'<div style="position:absolute;width:{size};height:{size};{p}">{CORNER.format(c=c)}</div>' for p in pos)

# ===== 1. message board, A3 =====
board=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
@page{{size:297mm 420mm;margin:0}}body{{margin:0}}
.b{{width:297mm;height:420mm;position:relative;overflow:hidden;text-align:center;
background:radial-gradient(ellipse at 50% 45%,rgba(190,40,70,.55),rgba(0,0,0,0) 62%),
repeating-linear-gradient(90deg,rgba(0,0,0,.28) 0 6mm,rgba(255,255,255,.03) 11mm,rgba(0,0,0,.22) 17mm),
linear-gradient(#5e0a20,#3a0514 60%,#22020b)}}
.spk{{position:absolute;inset:0;width:100%;height:100%}}
.f1{{position:absolute;inset:12mm;border:1.4mm solid transparent;border-image:linear-gradient(135deg,#9c7432,#f6e2a8,#b98a3e,#fbe9b4,#9c7432) 1}}
.f2{{position:absolute;inset:17mm;border:.4mm solid #d9b45f;opacity:.85}}
.in{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.seal{{width:46mm;height:46mm;filter:drop-shadow(0 1.2mm 2mm rgba(0,0,0,.6))}}
.cel{{font:italic 500 40pt 'Playfair Display';color:#fbf1e6;margin-top:22mm}}
.cel2{{font:600 15pt Jost;letter-spacing:10pt;color:#e8c983;text-transform:uppercase;margin-top:5mm}}
.name{{font:400 150pt 'Pinyon Script';line-height:1.05;margin-top:2mm;{GOLDTXT}filter:drop-shadow(0 1.2mm 1.8mm rgba(0,0,0,.5))}}
.orn{{width:140mm;margin:8mm 0 6mm}}
.tog{{font:italic 500 44pt 'Playfair Display';color:#fbf1e6}}
</style></head><body><div class="b">
{sparkles(1500,297,420,rmax=.75,star=.06)}
<div class="f1"></div><div class="f2"></div>{corners('26mm','15mm','#e2c27a')}
<div class="in">{seal(150,'B')}
<div class="cel">Celebrating</div>
<div class="cel2">a stronger</div>
<div class="name">Moitrayee</div>
{ORN}
<div class="tog">together</div>
</div></div></body></html>'''
open('message-board.html','w').write(board)

# ===== 2. name cards: tent, flat 100x140, 4 per A4 =====
people=['Moitrayee','Meenu','Henu','Sneha','Meetu','Rajni','Kaustubh']
def face(n,uid):
    return f'''<div class="face">{sparkles(90,100,70,cols=('#d9b45f','#c99a45','#e8c983'),rmax=.45,star=.1)}
<div class="frame"></div><div class="frame2"></div>
<div class="sw">{seal(64,uid)}</div><div class="nm">{n}</div>{ORN}</div>'''
cards=[f'<div class="card"><div class="half top">{face(n,f"a{i}")}</div><div class="half">{face(n,f"b{i}")}</div></div>' for i,n in enumerate(people)]
pages=[cards[i:i+4] for i in range(0,len(cards),4)]
nc=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
@page{{size:A4;margin:0}}body{{margin:0}}
.sheet{{width:210mm;height:297mm;display:grid;grid-template-columns:100mm 100mm;grid-template-rows:140mm 140mm;justify-content:center;align-content:center;page-break-after:always}}
.card{{width:100mm;height:140mm;position:relative;outline:.2mm dashed #d8c7b8}}
.half{{height:70mm;position:relative;overflow:hidden}}.top{{transform:rotate(180deg)}}
.card:after{{content:"";position:absolute;left:0;right:0;top:70mm;border-top:.2mm dotted #c9a45c}}
.face{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#fff9f3,#f7e8df 70%,#f1ddd2);text-align:center}}
.spk{{position:absolute;inset:0;width:100%;height:100%}}
.frame{{position:absolute;inset:3.2mm;border:.45mm solid #c9a45c}}.frame2{{position:absolute;inset:4.4mm;border:.15mm solid #dcc08a}}
.sw{{position:absolute;left:50%;top:8mm;transform:translateX(-50%)}}
.seal{{width:17mm;height:17mm;filter:drop-shadow(0 .4mm .5mm rgba(60,0,15,.35))}}
.nm{{position:absolute;left:0;right:0;top:28mm;font:400 36pt 'Pinyon Script';color:#7d1027;line-height:1.15}}
.orn{{position:absolute;left:30mm;width:40mm;bottom:9.5mm}}
</style></head><body>{"".join('<div class="sheet">'+"".join(p)+'</div>' for p in pages)}</body></html>'''
open('name-cards.html','w').write(nc)

# ===== 3. programme: A5 portrait, printed 2-up on A4 landscape =====
scenes=[('I','The Arrivals','A very short scene tonight. For once, Moitrayee got here first.'),
        ('II','The Glitter Bar','Choose your glitz, pick your glam.<br>Your options are waiting on the table.'),
        ('III','The Perfume Studio','Blend a scent that’s entirely your own.'),
        ('IV','The Open Party','No script. Eat, laugh, dance, chat, do as you please.')]
def prog(uid):
    sc=''.join(f'<div class="sc"><div class="n">Scene {r}</div><div class="t">{t}</div><div class="d">{d}</div></div>' for r,t,d in scenes)
    return f'''<div class="p">{sparkles(140,148,210,cols=('#d9b45f','#c99a45','#e8c983'),rmax=.45,star=.1)}
<div class="frame"></div><div class="frame2"></div>{corners('13mm','6.5mm','#c9a45c')}
<div class="in"><div class="sw">{seal(64,uid)}</div>
<div class="k">Tonight’s Programme</div>
<div class="c1">Celebrating a stronger</div><div class="nm">Moitrayee</div><div class="c2">together</div>
{ORN}{sc}{ORN}
<div class="cast"><span>Starring</span> <b>Moitrayee</b><br>with Meenu, Henu, Sneha, Meetu &amp; Rajni<br><span>Hosted by</span> Kaustubh</div></div></div>'''
css=f'''.p{{width:148mm;height:210mm;position:relative;overflow:hidden;text-align:center;background:radial-gradient(ellipse at 50% 25%,#fff9f3,#f7e8df 70%,#f1ddd2);color:#3a1a24}}
.spk{{position:absolute;inset:0;width:100%;height:100%}}
.frame{{position:absolute;inset:5mm;border:.5mm solid #c9a45c}}.frame2{{position:absolute;inset:6.6mm;border:.18mm solid #dcc08a}}
.in{{position:absolute;inset:13mm 15mm 12mm;display:flex;flex-direction:column;align-items:center}}
.seal{{width:15mm;height:15mm;filter:drop-shadow(0 .4mm .5mm rgba(60,0,15,.35))}}
.k{{font:600 7pt Jost;letter-spacing:3.5pt;text-transform:uppercase;color:#a87f37;margin-top:3mm}}
.c1{{font:italic 500 12.5pt 'Playfair Display';color:#5a2a3a;margin-top:3.5mm}}
.nm{{font:400 40pt 'Pinyon Script';color:#7d1027;line-height:1.1}}
.c2{{font:italic 500 12.5pt 'Playfair Display';color:#5a2a3a;margin-top:2.5mm}}
.orn{{width:46mm;margin:4.5mm 0 3.5mm}}
.sc{{margin:2.2mm 0}}
.n{{font:600 6.8pt Jost;letter-spacing:3pt;text-transform:uppercase;color:#a87f37}}
.t{{font:500 14.5pt 'Playfair Display';color:#7d1027;margin-top:.6mm}}
.d{{font:italic 500 9.6pt 'Playfair Display';color:#6b4a58;margin-top:.6mm;line-height:1.35}}
.cast{{font:italic 500 9.6pt 'Playfair Display';color:#5a2a3a;line-height:1.6}}
.cast span{{font:600 6.5pt Jost;font-style:normal;letter-spacing:2.5pt;text-transform:uppercase;color:#a87f37}}
.cast b{{font:400 17pt 'Pinyon Script';color:#7d1027}}'''
open('programme.html','w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>@page{{size:148mm 210mm;margin:0}}body{{margin:0}}{css}</style></head><body>{prog("P")}</body></html>')
open('programme-2up.html','w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>@page{{size:297mm 210mm;margin:0}}body{{margin:0}}.sh{{display:flex;width:297mm;height:210mm}}.sh .p{{outline:.2mm dashed #d8c7b8}}{css}</style></head><body><div class="sh">{prog("P1")}{prog("P2")}</div></body></html>')
