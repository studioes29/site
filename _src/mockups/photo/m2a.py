import cv2,numpy as np,gc
K=1.5  # toile : le cadre du site (2400 x 1800) agrandi, la photo HD par-dessus
c=cv2.imread('m2.png');W,H=int(2400*K),int(1800*K);T=cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
i1=cv2.imread('i1.jpg');Hd=np.float64([[0.6694,0.0003,547.974],[-0.0003,0.6701,109.2486],[0,0,1]])@np.diag([.4,.4,1]);Hk=np.diag([K,K,1])@Hd
s=np.linalg.norm(Hk[:2,0]);i1=cv2.GaussianBlur(i1,(0,0),.45/s*.6)
w=cv2.warpPerspective(i1,Hk,(W,H),flags=cv2.INTER_CUBIC);m=np.zeros(i1.shape[:2],np.uint8);m[430:-20,14:-14]=255;m=cv2.warpPerspective(m,Hk,(W,H));m=cv2.GaussianBlur(cv2.erode(m,np.ones((25,25))),(0,0),8).astype(np.float32)[...,None]/255
# raccord de teinte entre les deux versions
z=(m[...,0]>.99);z[::1]&=True;ga=[(w[...,k][z].mean()/T[...,k][z].mean()) for k in range(3)];print('teinte',ga);T*=np.float32(ga)
T=T*(1-m)+w*m;cv2.imwrite('toile2.png',np.clip(T,0,255).astype(np.uint8));print(T.shape)
cv2.imwrite('toile2.jpg',cv2.resize(np.clip(T,0,255).astype(np.uint8)[500:2300,500:3000],None,fx=.75,fy=.75,interpolation=3))
