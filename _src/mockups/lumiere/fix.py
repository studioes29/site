import cv2,numpy as np
from plate import *
S_=np.load('S.npy');E=np.load('E.npy');g=E/S_
# coupure du montant droit : on prolonge le montant le long de sa propre direction
y0,y1=960,1225;out=S_.copy();xs=np.arange(1880,2220)
def bande(y): # position du montant à la ligne y (interpolée entre deux relevés)
    return 0
def centre(y):
    r=S_[y-3:y+4,1930:2140].mean(0);r=cv2.GaussianBlur(r[None],(0,0),9)[0];return 1930+r.argmin()
ya,yb=900,1290;ca,cb=centre(ya),centre(yb);print(ca,cb)
for y in range(y0,y1):
    t=(y-ya)/(yb-ya);cx=ca+(cb-ca)*t;w=np.arange(-170,171)
    A=np.interp(ca+w,np.arange(W),S_[ya]);B=np.interp(cb+w,np.arange(W),S_[yb]);v=A*(1-t)+B*t
    k=min(1,(y-y0)/40,(y1-1-y)/40);k=max(0,k)*np.clip((170-abs(w))/60,0,1)
    X=np.arange(int(cx-165),int(cx+165));vv=np.interp(X-cx,w,v);kk=np.interp(X-cx,w,k);out[y,X]=out[y,X]*(1-kk)+vv*kk
np.save('S.npy',out.astype(np.float32));np.save('G.npy',(g).astype(np.float32))
# position de la lampe : les ombres des montants convergent vers son aplomb
L=[(((715,0),(660,933))),((540,0),(340,933)),((905,0),(990,933)),((375,0),(45,933)),((1095,0),(1350,933))]
M=np.zeros((2,2));b=np.zeros(2)
for a,c_ in L:
    q=i2w(np.float64([a,c_])*3000/1400);d=q[1]-q[0];d/=np.linalg.norm(d);Q=np.eye(2)-np.outer(d,d);M+=Q;b+=Q@q[0]
n=np.linalg.solve(M,b);print('aplomb lampe',n)
cv2.imwrite('Sv.jpg',cv2.resize(np.clip((out*g/1.1)**(1/2.2),0,1)*255,(1400,933)))
