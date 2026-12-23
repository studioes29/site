import cv2,numpy as np
from reg import reg
def basis(u,v,n=5):
    return np.stack([u**i*v**j for i in range(n+1) for j in range(n+1-i)],-1)
def fit(A,B,w,h,n=5,it=6):
    u=A[:,0]/w*2-1;v=A[:,1]/h*2-1;ok=np.ones(len(A),bool)
    for k in range(it):
        X=basis(u[ok],v[ok],n);L=1e-3*len(X)*np.eye(X.shape[1])*1e-3
        C=np.linalg.solve(X.T@X+L,X.T@B[ok]);r=np.hypot(*(basis(u,v,n)@C-B).T);ok=r<max(2.0,2.5*np.median(r[ok]))
    return C,ok,r
if __name__=='__main__':
  ph=cv2.imread('m1.jpg');H0,W0=ph.shape[:2]
  out={}
  for p in (8,9):
      at=cv2.imread('at%d.png'%p);h,w=at.shape[:2]
      # correspondances locales : la page est courbe, on relâche l'homographie
      s=cv2.SIFT_create(30000,contrastThreshold=.01);g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
      sc=.5;at2=cv2.resize(at,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA)
      k1,d1=s.detectAndCompute(g(at2),None);k2,d2=s.detectAndCompute(g(ph),None)
      m=cv2.BFMatcher().knnMatch(d1,d2,k=2);G=[a for a,b in m if a.distance<.72*b.distance]
      A=np.float32([k1[a.queryIdx].pt for a in G])/.75;B=np.float32([k2[a.trainIdx].pt for a in G])
      Hm,i=cv2.findHomography(A,B,cv2.USAC_MAGSAC,90);i=i.ravel().astype(bool);A,B=A[i],B[i];print(p,len(G),i.sum())
      C,ok,r=fit(A,B,w,h,3);C,ok2,r=fit(A[ok],B[ok],w,h,5);A=A[ok][ok2];B=B[ok][ok2];print(' retenus',len(A),'erreur médiane',np.median(r[ok2]),'95e',np.percentile(r[ok2],95), 'étendue',A.min(0),A.max(0))
      out['C%d'%p]=C;out['A%d'%p]=A;out['B%d'%p]=B
  np.savez('m1.npz',**out)
  v=ph.copy()
  for p in (8,9):
      C=out['C%d'%p];t=np.linspace(-1,1,60)
      for a in np.linspace(-1,1,9):
          for uu,vv in ((np.full(60,a),t),(t,np.full(60,a))):
              q=(basis(uu,vv)@C).astype(int);cv2.polylines(v,[q.reshape(-1,1,2)],False,(0,255,0) if abs(a)<1 else (0,0,255),4)
  cv2.imwrite('v1.jpg',cv2.resize(v[300:2800,500:4100],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
