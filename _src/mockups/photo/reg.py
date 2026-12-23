import cv2,numpy as np,sys
def reg(flat,photo,mask=None,n=20000,th=4,ratio=.75,guess=None):
    s=cv2.SIFT_create(n,contrastThreshold=.02);g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
    k1,d1=s.detectAndCompute(g(flat),None);k2,d2=s.detectAndCompute(g(photo),mask)
    m=cv2.BFMatcher().knnMatch(d1,d2,k=2);G=[a for a,b in m if a.distance<ratio*b.distance]
    A=np.float32([k1[a.queryIdx].pt for a in G]);B=np.float32([k2[a.trainIdx].pt for a in G])
    H,i=cv2.findHomography(A,B,cv2.USAC_MAGSAC,th);return H,A,B,i.ravel().astype(bool)
if __name__=='__main__':
    ph=cv2.imread('/home/claude/site/projets/atrium/img/couv.webp');ph=cv2.resize(ph,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC);cv2.imwrite('m2.png',ph)
    at=cv2.imread('at1.png');h,w=at.shape[:2]
    H,A,B,i=reg(at,ph);print(len(A),i.sum())
    q=cv2.perspectiveTransform(np.float32([[[0,0],[w,0],[w,h],[0,h]]]),H)[0];print(q)
    # deuxième exemplaire : les correspondances restantes
    r=~i;H2,i2=cv2.findHomography(A[r],B[r],cv2.USAC_MAGSAC,4);q2=cv2.perspectiveTransform(np.float32([[[0,0],[w,0],[w,h],[0,h]]]),H2)[0];print(i2.sum(),q2)
    np.savez('m2.npz',H=H,H2=H2)
    v=ph.copy();cv2.polylines(v,[q.astype(int)],True,(0,255,0),2);cv2.polylines(v,[q2.astype(int)],True,(0,255,255),2)
    cv2.imwrite('v2.jpg',v[380:1450,400:2000])
