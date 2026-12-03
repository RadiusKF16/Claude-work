import cv2,numpy as np,json,sys
T=json.load(open('track.json'))
rng=np.random.default_rng(1)
def clean(i,R=.80):
    im=cv2.imread('C/c%04d.jpg'%i).astype(np.float32); r=T[str(i)]
    em=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(em,((r['cx'],r['cy']),(r['a']*R,r['b']*R),r['ang']),255,-1)
    v=im.max(2); inner=em>0
    med=np.percentile(v[inner],45)
    good=((v<med)&inner).astype(np.float32)
    k=int(r['a']/7)|1
    num=cv2.GaussianBlur(im*good[...,None],(k,k),0); den=cv2.GaussianBlur(good,(k,k),0)[...,None]
    fill=num/np.maximum(den,1e-3)
    n=rng.standard_normal(im.shape[:2]).astype(np.float32); n=cv2.GaussianBlur(n,(3,3),0)*2.5
    fill+=n[...,None]
    f=cv2.GaussianBlur(em.astype(np.float32)/255,(0,0),max(2,r['a']/120))[...,None]
    out=im*(1-f)+fill*f
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    o=[cv2.resize(clean(i),(360,640)) for i in map(int,sys.argv[1:])]
    cv2.imwrite('cln.jpg',np.hstack(o))
