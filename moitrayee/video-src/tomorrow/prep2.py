import cv2,numpy as np,json,os,glob
from clean import clean,T
from homo import H
for p in glob.glob('W/*'): os.remove(p)
ids=list(range(142,298)); X=np.array(ids)
def fit(key,deg=3):
    y=np.array([T[str(i)][key] for i in ids]); p=np.polyfit(X,y,deg); return {i:float(np.polyval(p,i)) for i in ids}
cx,cy,dd,db=fit('cx'),fit('cy'),fit('a'),fit('b')
seal=lambda i:dict(cx=cx[i],cy=cy[i],r=(dd[i]+db[i])/4)
LAST=int(os.environ.get('LAST',292))
meta=[]; o=0
def put(img,m,fg=None):
    global o; cv2.imwrite('W/w%04d.jpg'%o,img,[cv2.IMWRITE_JPEG_QUALITY,95])
    if fg is not None: cv2.imwrite('W/g%04d.png'%o,fg); m['fg']=1
    meta.append(m); o+=1
for i in range(1,127): put(cv2.imread('C/c%04d.jpg'%i),None)
raw142=cv2.imread('C/c0142.jpg'); cl142=clean(142); s0=seal(142)
for k in range(127,142):
    raw=cv2.imread('C/c%04d.jpg'%k)
    M,_,_=H(k,142); Mi=cv2.invertAffineTransform(M)
    wr=cv2.warpAffine(raw142,Mi,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    wc=cv2.warpAffine(cl142,Mi,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    p=Mi@np.array([s0['cx'],s0['cy'],1.0]); sc=float(np.sqrt(abs(np.linalg.det(Mi[:,:2])))); r=s0['r']*sc
    from lift import clean_at,stamp_kf
    sm=stamp_kf(o,p[0],p[1],r,raw.shape[:2])
    bg=clean_at(raw,p[0],p[1],r)
    disc=np.zeros(sm.shape,np.float32); cv2.circle(disc,(int(p[0]),int(p[1])),int(r*1.3),1,-1)
    fg=np.dstack([raw,(np.clip(sm*disc,0,1)*255).astype(np.uint8)])
    put(np.clip(bg,0,255).astype(np.uint8),dict(cx=float(p[0]),cy=float(p[1]),r=r,al=1),fg)
for i in range(142,LAST+1): put(clean(i),dict(seal(i),al=1))
json.dump(meta,open('W/meta.json','w')); open('W/meta.js','w').write('window.META='+json.dumps(meta)+';'); print(o)
