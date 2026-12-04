import math,sys
sys.path.insert(0,'.')
from flora import *
FONTS='<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&display=block" rel="stylesheet">'
W,H=210,297
def scallop(x0,y0,x1,y1,r):
    # scalloped rectangle path, bumps of radius r
    nx=round((x1-x0)/(2*r)); ny=round((y1-y0)/(2*r)); sx=(x1-x0)/nx; sy=(y1-y0)/ny
    d=f'M{x0} {y0}'
    for i in range(nx): d+=f'A{sx/2:.2f} {sx/2:.2f} 0 0 1 {x0+(i+1)*sx:.2f} {y0}'
    for i in range(ny): d+=f'A{sy/2:.2f} {sy/2:.2f} 0 0 1 {x1} {y0+(i+1)*sy:.2f}'
    for i in range(nx): d+=f'A{sx/2:.2f} {sx/2:.2f} 0 0 1 {x1-(i+1)*sx:.2f} {y1}'
    for i in range(ny): d+=f'A{sy/2:.2f} {sy/2:.2f} 0 0 1 {x0} {y1-(i+1)*sy:.2f}'
    return d+'Z'
IV='#fbeae6'
g=[]
# --- top-left spray ---
g+= [stem([(28,175),(18,120),(40,70)],.8), stem([(60,52),(95,30),(130,36)],.7)]
for x,y,l,a,dk in [(30,88,20,200,0),(24,112,18,165,1),(20,140,17,200,0),(26,160,15,150,1),(78,32,18,-35,0),(96,40,16,20,1),(110,30,15,-20,0),(70,85,18,40,1),(38,40,19,240,1),(86,60,16,10,0)]:
    g.append(leaf(x,y,l,a,bool(dk)))
g+= [sprig(62,48,-25,48,5,2.2), sprig(30,122,200,16,2,1.9), sprig(28,150,160,14,2,1.8), sprig(70,74,35,26,3,1.9), sprig(40,82,120,22,3,1.8)]
for x,y,l,a,dk in [(64,78,17,70,1),(34,66,18,190,0),(72,50,15,-60,1),(46,40,16,-100,0)]:
    g.append(leaf(x,y,l,a,bool(dk)))
g+= [rose(74,78,9,40), rose(52,62,24,10), blossom(30,108,11,15), blossom(26,138,9.5,40), blossom(82,48,8,-10)]
# --- bottom-right cluster ---
g+= [stem([(115,262),(150,262),(190,232)],.7)]
for x,y,l,a,dk in [(178,236,17,-60,0),(184,250,16,-15,1),(150,262,16,175,0),(140,258,14,200,1),(166,270,14,120,0)]:
    g.append(leaf(x,y,l,a,bool(dk)))
g+= [sprig(150,262,190,32,4,1.9), blossom(170,252,11,20), blossom(186,266,7.5,50)]
bow=f'''<g stroke="{IV}" fill="none" stroke-width=".45" stroke-linecap="round">
<path d="M58 0H98M122 0H162"/><path d="M110 0C104 -6 98 -5 99 -1C100 3 106 1 110 0C114 1 120 3 121 -1C122 -5 116 -6 110 0Z"/>
<path d="M110 0C107 4 104 7 101 8M110 0C113 4 116 7 119 8"/><circle cx="110" cy="0" r="1" fill="{IV}"/></g>'''
html=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>@page{{size:A4;margin:0}}body{{margin:0}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 {W} {H}">{DEFS}
<rect width="{W}" height="{H}" fill="#440609"/>
<path d="{scallop(9,9,201,288,4.6)}" fill="#52080d" stroke="#671215" stroke-width=".6"/>
<path d="{scallop(14,14,196,283,4.2)}" fill="none" stroke="#671215" stroke-width=".5"/>
{''.join(g)}
<g font-family="Pinyon Script" fill="{IV}" text-anchor="middle">
<text x="115" y="132" font-size="17">Celebrating a stronger</text>
<text x="113" y="172" font-size="44">Moitrayee</text>
<g transform="translate(3,190)">{bow}</g>
<text x="113" y="214" font-size="22">together</text>
<path transform="translate(6,0)" d="M150 212c-2-3-6-2-5 1c1 2 5 4 5 4c0 0 4-2 5-4c1-3-3-4-5-1z" fill="none" stroke="{IV}" stroke-width=".5"/>
</g></svg></body></html>'''
open('message-board.html','w').write(html)
