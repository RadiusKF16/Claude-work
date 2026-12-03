import cv2,numpy as np,json,os
from clean import clean,T
os.makedirs('W',exist_ok=True)
ids=list(range(142,298)); 
X=np.array(ids); 
def fit(key,deg=3):
    y=np.array([T[str(i)][key] for i in ids]); p=np.polyfit(X,y,deg); return {i:float(np.polyval(p,i)) for i in ids}
cx,cy=fit('cx'),fit('cy'); D={i:(T[str(i)]['a']+T[str(i)]['b'])/2 for i in ids}
dd=fit('a'); db=fit('b')
seal=lambda i:dict(cx=cx[i],cy=cy[i],r=(dd[i]+db[i])/4)
meta=[]; o=0
def put(img,m):
    global o; cv2.imwrite('W/w%04d.jpg'%o,img,[cv2.IMWRITE_JPEG_QUALITY,95]); meta.append(m); o+=1
for i in range(1,127): put(cv2.imread('C/c%04d.jpg'%i),None)
from homo import H
NB=6
I2=np.float32([[1,0,0],[0,1,0]])
for k in range(NB):
    w=(k+1)/(NB+1); w=w*w*(3-2*w)
    M,_,_=H(127+k,142+k); Mi=cv2.invertAffineTransform(M)
    Ma=(I2*(1-w)+M*w).astype(np.float32); Mb=(I2*w+Mi*(1-w)).astype(np.float32)
    a=cv2.warpAffine(cv2.imread('C/c%04d.jpg'%(127+k)),Ma,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    b=cv2.warpAffine(clean(142+k),Mb,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    sm=seal(142+k); p=Mb@np.array([sm['cx'],sm['cy'],1.0]); sc=float(np.sqrt(abs(np.linalg.det(Mb[:,:2]))))
    put(np.clip(a*(1-w)+b*w,0,255).astype(np.uint8),dict(cx=float(p[0]),cy=float(p[1]),r=sm['r']*sc,al=w))
for i in range(142+NB,298): put(clean(i),dict(seal(i),al=1))
json.dump(meta,open('W/meta.json','w')); print(o)
