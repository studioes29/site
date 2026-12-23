import cv2,numpy as np
from cam import *
f=12000.;K=np.float64([[f,0,W/2],[0,f,H/2],[0,0,1]]);S=21.0;S2=S*1169/2480
obj=np.float64([[0,0,0],[S,0,0],[S,S2,0],[0,S2,0]])
ok,rv,tv=cv2.solvePnP(obj,D2,K,None,flags=cv2.SOLVEPNP_IPPE);R=cv2.Rodrigues(rv)[0]
print('reproj',np.abs(cv2.projectPoints(obj,rv,tv,K,None)[0][:,0]-D2).max())
P=K@np.c_[R,tv]; Hw=P[:,[0,1,3]]  # monde z=0 -> image
Hi=np.linalg.inv(Hw)
def w2i(X,z=0): X=np.atleast_2d(X); q=(P@np.c_[X,np.full(len(X),z),np.ones(len(X))].T).T; return q[:,:2]/q[:,2:]
def i2w(p): p=np.atleast_2d(p); q=(Hi@np.c_[p,np.ones(len(p))].T).T; return q[:,:2]/q[:,2:]
d1=i2w(D1); print('D1 monde',d1.round(2),np.linalg.norm(np.diff(np.r_[d1,d1[:1]],axis=0),axis=1).round(2))
C=-R.T@tv[:,0]; print('cam',C); up=np.sign(C[2]); 
print('elevation camera',np.degrees(np.arcsin(abs(C[2]-0)/np.linalg.norm(C-[10,5,0]))))
if __name__=='__main__':
    # barres de la fenetre (verticales) : deux points relevés de chaque côté
    L=lambda n:cv2.imread(f'inv_{n}.png',-1).astype(np.float32)/255
    b,h=L('background'),L('highlights'); bg=np.float32([205,218,235])/255
    al=b[...,3:]; c=bg+al*(b[...,:3]-1); c=np.clip(c,0,1); hh=h[...,:3]*h[...,3:]; c=1-(1-c)*(1-hh)
    lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
    E=lin(c)/lin(bg); np.save('E0.npy',E.astype(np.float32)); print(E[1000,1000],E[1800,100],E[60,1300],E.max())
    cv2.imwrite('E0.jpg',np.clip(E,0,1.2)/1.2*255)
