import math,random
R_=random.Random(11)
DEFS='''<defs>
<radialGradient id="pet" cx="50%" cy="85%" r="90%"><stop offset="0" stop-color="#220100"/><stop offset=".4" stop-color="#420405"/><stop offset=".7" stop-color="#6d0a0e"/><stop offset=".9" stop-color="#8b1216"/><stop offset="1" stop-color="#a01b23"/></radialGradient>
<radialGradient id="petd" cx="50%" cy="90%" r="95%"><stop offset="0" stop-color="#220100"/><stop offset=".5" stop-color="#570708"/><stop offset=".85" stop-color="#7f0b11"/><stop offset="1" stop-color="#991a1f"/></radialGradient>
<radialGradient id="bl" cx="50%" cy="100%" r="100%"><stop offset="0" stop-color="#560707"/><stop offset=".55" stop-color="#85171b"/><stop offset=".85" stop-color="#971d1f"/><stop offset="1" stop-color="#be3537"/></radialGradient>
<radialGradient id="ber" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#be4832"/><stop offset=".45" stop-color="#9a2221"/><stop offset="1" stop-color="#630c09"/></radialGradient>
<linearGradient id="lf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#62492c"/><stop offset=".5" stop-color="#8f7256"/><stop offset="1" stop-color="#6e5335"/></linearGradient>
<linearGradient id="lf2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a3b1a"/><stop offset=".5" stop-color="#7f6144"/><stop offset="1" stop-color="#5f4323"/></linearGradient>
<radialGradient id="sh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>'''
def petal(w,h,fill,edge='#a01b23',ew=.6):
    # petal pointing up from origin
    return (f'<path d="M0 0C{-w*.9:.1f} {-h*.25:.1f} {-w:.1f} {-h*.8:.1f} {-w*.45:.1f} {-h:.1f}Q0 {-h*1.08:.1f} {w*.45:.1f} {-h:.1f}'
            f'C{w:.1f} {-h*.8:.1f} {w*.9:.1f} {-h*.25:.1f} 0 0Z" fill="{fill}" stroke="{edge}" stroke-width="{ew}" stroke-opacity=".55"/>')
def rose(x,y,r,rot=0):
    s=[f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">',f'<circle r="{r*1.2:.1f}" fill="url(#sh)" transform="translate({r*.1:.1f},{r*.14:.1f})"/>']
    layers=[(6,1.0,.66,"url(#petd)"),(6,.84,.58,"url(#pet)"),(5,.68,.5,"url(#pet)"),(5,.52,.42,"url(#pet)"),(4,.38,.34,"url(#pet)"),(3,.25,.26,"url(#petd)")]
    off=0
    for n,L,W,f in layers:
        off+=R_.uniform(20,40)
        for k in range(n):
            a=off+k*360/n+R_.uniform(-7,7)
            s.append(f'<g transform="rotate({a:.1f})">{petal(r*W,r*L*R_.uniform(.93,1.05),f,"#a01b23",.6)}</g>')
    for i in range(3):
        rr=r*(.12-.03*i); s.append(f'<path d="M{-rr:.1f} {rr*.2:.1f}A{rr:.1f} {rr:.1f} 0 1 1 {rr*.4:.1f} {rr:.1f}" fill="none" stroke="#220100" stroke-width="{.9-.2*i:.1f}" transform="rotate({i*120})"/>')
    s.append('</g>'); return ''.join(s)
def blossom(x,y,r,rot=0):
    s=[f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">']
    for k in range(5):
        s.append(f'<g transform="rotate({k*72:.1f})"><path d="M0 0C{-r*.55:.1f} {-r*.2:.1f} {-r*.62:.1f} {-r*.85:.1f} {-r*.22:.1f} {-r:.1f}Q0 {-r*.88:.1f} {r*.22:.1f} {-r:.1f}C{r*.62:.1f} {-r*.85:.1f} {r*.55:.1f} {-r*.2:.1f} 0 0Z" fill="url(#bl)" stroke="#be3537" stroke-width=".45" stroke-opacity=".7"/>'
                 f'<path d="M0 {-r*.15:.1f}L0 {-r*.7:.1f}" stroke="#560707" stroke-width=".45" opacity=".6"/></g>')
    for k in range(10):
        a=k*36*math.pi/180; s.append(f'<line x1="0" y1="0" x2="{math.cos(a)*r*.28:.1f}" y2="{math.sin(a)*r*.28:.1f}" stroke="#906831" stroke-width=".45"/><circle cx="{math.cos(a)*r*.3:.1f}" cy="{math.sin(a)*r*.3:.1f}" r="{r*.035:.2f}" fill="#b7883d"/>')
    s.append(f'<circle r="{r*.13:.1f}" fill="#603812"/></g>')
    return ''.join(s)
def leaf(x,y,l,ang,dark=False):
    w=l*.3
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="M0 0C{l*.3:.1f} {-w:.1f} {l*.75:.1f} {-w*.8:.1f} {l:.1f} 0C{l*.75:.1f} {w*.8:.1f} {l*.3:.1f} {w:.1f} 0 0Z" fill="url(#{"lf2" if dark else "lf"})" stroke="#a48364" stroke-width=".35" stroke-opacity=".6"/>'
            f'<path d="M0 0Q{l*.5:.1f} {-w*.08:.1f} {l*.95:.1f} 0" stroke="#b89978" stroke-width=".4" fill="none" opacity=".6"/></g>')
def berry(x,y,r):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#ber)"/><circle cx="{x-r*.35:.1f}" cy="{y-r*.35:.1f}" r="{r*.22:.1f}" fill="#f2b196" opacity=".55"/>'
def stem(pts,w=.9):
    d='M'+' '.join(f'{a:.1f} {b:.1f}' for a,b in pts[:1])+'Q'+' '.join(f'{a:.1f} {b:.1f}' for a,b in pts[1:])
    return f'<path d="{d}" fill="none" stroke="#805832" stroke-width="{w}" stroke-linecap="round"/>'
def sprig(x,y,ang,L,nb=4,r=2.2):
    # berry sprig: main stalk with berries at ends of short twigs
    a=math.radians(ang); ex,ey=x+math.cos(a)*L,y+math.sin(a)*L
    s=[stem([(x,y),((x+ex)/2+math.sin(a)*L*.12,(y+ey)/2-math.cos(a)*L*.12),(ex,ey)],.7)]
    for i in range(nb):
        t=(i+1)/(nb+.3); px,py=x+(ex-x)*t,y+(ey-y)*t; side=1 if i%2 else -1; b=a+side*.8
        bx,by=px+math.cos(b)*L*.18,py+math.sin(b)*L*.18
        s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#805832" stroke-width=".5"/>'+berry(bx,by,r*R_.uniform(.8,1.15)))
    s.append(berry(ex,ey,r*1.1)); return ''.join(s)
