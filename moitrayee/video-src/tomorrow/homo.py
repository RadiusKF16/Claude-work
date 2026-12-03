import cv2,numpy as np
def H(a,b):
    A=cv2.cvtColor(cv2.imread('C/c%04d.jpg'%a),cv2.COLOR_BGR2GRAY);B=cv2.cvtColor(cv2.imread('C/c%04d.jpg'%b),cv2.COLOR_BGR2GRAY)
    o=cv2.ORB_create(4000);ka,da=o.detectAndCompute(A,None);kb,db=o.detectAndCompute(B,None)
    m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(da,db)
    pa=np.float32([ka[x.queryIdx].pt for x in m]);pb=np.float32([kb[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=4)
    return M,int(inl.sum()),len(m)
if __name__=='__main__':
    for a,b in [(127,142),(129,144),(131,146),(140,142),(142,150)]: print(a,b,*H(a,b))
