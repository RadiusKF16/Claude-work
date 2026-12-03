import cv2,numpy as np,json,sys
res={}
for i in range(100,298):
    im=cv2.imread('C/c%04d.jpg'%i)
    if im is None: break
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    h,s,v=hsv[...,0].astype(int),hsv[...,1].astype(int),hsv[...,2].astype(int)
    m=(((h<12)|(h>165))&(s>70)&(v<150)&(v>15)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    if n<2: continue
    k=1+np.argmax(st[1:,4])
    cs,_=cv2.findContours((lab==k).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=len); hull=cv2.convexHull(c)
    (cx,cy),(a,b),ang=cv2.fitEllipse(hull)
    # gold text inside
    em=np.zeros(m.shape,np.uint8); cv2.ellipse(em,((cx,cy),(a*.86,b*.86),ang),255,-1)
    g=((v>110)&(h>=8)&(h<=35)&(s>40)&(em>0))
    ys,xs=np.nonzero(g)
    if len(xs)>50:
        P=np.stack([xs-xs.mean(),ys-ys.mean()]);C=np.cov(P);w,V=np.linalg.eigh(C);d=V[:,1]
        ta=np.degrees(np.arctan2(d[1],d[0])); ta=(ta+90)%180-90
    else: ta=None
    res[i]=dict(cx=cx,cy=cy,a=a,b=b,ang=ang,ta=ta,area=int(st[k,4]),gold=len(xs))
    print(i,'%.0f %.0f %.0f %.0f %.0f'%(cx,cy,a,b,ang),ta and round(ta,1),len(xs))
json.dump(res,open('track.json','w'))
