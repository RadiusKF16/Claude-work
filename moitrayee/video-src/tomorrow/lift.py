import cv2,numpy as np
rng=np.random.default_rng(2)
def clean_at(im,cx,cy,r,R=.80):
    im=im.astype(np.float32)
    em=np.zeros(im.shape[:2],np.uint8); cv2.circle(em,(int(cx),int(cy)),int(r*R),255,-1)
    v=im.max(2); inner=em>0; med=np.percentile(v[inner],45)
    good=((v<med)&inner).astype(np.float32); k=int(r/3.5)|1
    fill=cv2.GaussianBlur(im*good[...,None],(k,k),0)/np.maximum(cv2.GaussianBlur(good,(k,k),0)[...,None],1e-3)
    fill+=cv2.GaussianBlur(rng.standard_normal(im.shape[:2]).astype(np.float32),(3,3),0)[...,None]*2.5
    f=cv2.GaussianBlur(em.astype(np.float32)/255,(0,0),max(2,r/60))[...,None]
    return np.clip(im*(1-f)+fill*f,0,255)
def stamp_mask(im,cx,cy,r):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); h,s,v=[hsv[...,i].astype(int) for i in range(3)]
    reg=np.zeros(h.shape,np.uint8); cv2.circle(reg,(int(cx),int(cy)),int(r*1.9),1,-1)
    B=((h>=10)&(h<=35)&(s>70)&(v>95)&(reg>0)).astype(np.uint8)
    K=max(5,int(r/9))|1; B=cv2.morphologyEx(B,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(K,K)))
    n,lab,st,_=cv2.connectedComponentsWithStats(B); m=np.zeros(h.shape,np.float32)
    if n<2: return m
    k=1+np.argmax(st[1:,4])
    if st[k,4]<(r*r*.15): return m
    ys,xs=np.nonzero(lab==k); P=np.stack([xs,ys],1).astype(np.float32)
    d=P.mean(0)-np.array([cx,cy]); d=d/ (np.linalg.norm(d)+1e-6)
    pts=np.vstack([P,P+d*3*r]).astype(np.int32)
    cv2.fillConvexPoly(m,cv2.convexHull(pts),1.0)
    m=cv2.dilate(m,np.ones((5,5),np.uint8)); return cv2.GaussianBlur(m,(0,0),2)
KF={126:(147,152,52,35),130:(150,130,52,33),134:(160,94,57,43),138:(185,42,57,41),142:(211,-14,55,38)}
def head(o):
    ks=sorted(KF); o=min(max(o,ks[0]),ks[-1])
    for a,b in zip(ks,ks[1:]):
        if a<=o<=b: w=(o-a)/(b-a); return [KF[a][j]*(1-w)+KF[b][j]*w for j in range(4)]
def stamp_kf(o,cx,cy,r,shape):
    hx,hy,rx,ry=head(o); s=4*r/300; X=cx-2*r+hx*s; Y=cy-2*r+hy*s
    m=np.zeros(shape,np.float32)
    d=np.array([.3,-1.]); d/=np.linalg.norm(d)
    th=np.linspace(0,2*np.pi,90); P=np.stack([X+rx*s*np.cos(th),Y+ry*s*np.sin(th)],1)
    pts=np.vstack([P,P+d*4*r]).astype(np.int32)
    cv2.fillConvexPoly(m,cv2.convexHull(pts),1.0)
    return cv2.GaussianBlur(m,(0,0),max(1.5,r/80))
