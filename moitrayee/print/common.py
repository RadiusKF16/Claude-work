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

