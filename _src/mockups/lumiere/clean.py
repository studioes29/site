import cv2,numpy as np
from plate import *
k=3000/1400
for a,b in(((715,0),(660,933)),((540,0),(340,933)),((905,0),(990,933)),((375,0),(45,933)),((1095,0),(1350,933)),((1140,205),(130,770)),((1290,745),(1010,900)),((700,0),(330,165))):
    q=i2w(np.float64([a,b])*k);d=q[1]-q[0];print((a,b),'angle monde %.1f'%np.degrees(np.arctan2(d[1],d[0])),q.round(1).tolist())
print('coins',i2w([[0,0],[W,0],[W,H],[0,H]]).round(1).tolist())
E0=np.load('E0.npy');L=(E0*np.float32([.0722,.7152,.2126])).sum(-1)
# 1. arêtes et ombres des cartes
m=np.zeros((H,W),np.uint8);
for q in(D1,D2):
    cv2.polylines(m,[np.int32(q)],True,255,26)
r=[tuple(D1[1]),tuple(D1[2])];cv2.fillPoly(m,[np.int32([D1[1]+[-20,-14],D1[1]+[26,8],(D1[1]+D1[2])/2+[70,75],D1[2]+[16,30],D1[2]+[-20,-14]])],255)
r=D2;cv2.fillPoly(m,[np.int32([D2[1]+[-20,-14],D2[1]+[22,8],(D2[1]+D2[2])/2+[36,40],D2[2]+[10,26],D2[2]+[-20,-14]])],255)
c=np.zeros((H,W),np.float32)
for q in(D1,D2): cv2.fillPoly(c,[np.int32(q)],1.)
# 2. niveau papier / table : rapport mesuré de part et d'autre des arêtes hautes
lb=cv2.GaussianBlur(L,(0,0),4);rat=[]
for q in(D1,D2):
    cen=q.mean(0)
    for a,b in((0,1),(3,0)):
        for t in np.linspace(.08,.92,40):
            p=q[a]*(1-t)+q[b]*t;n=(cen-p);e=q[b]-q[a];n-=e*(n@e)/(e@e);n/=np.linalg.norm(n)
            i,o=p+n*22,p-n*22;rat.append(lb[int(i[1]),int(i[0])]/lb[int(o[1]),int(o[0])])
print('papier/table',np.percentile(rat,[10,50,90]));g=np.median(rat)
L2=L/(1+(g-1)*c)
det=L2/cv2.GaussianBlur(L2,(0,0),9)
sm=L2.copy();q8=np.clip(L2/1.3*65535,0,65535).astype(np.uint16)
s=4;sl=cv2.resize(L2,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_AREA);ml=cv2.resize(m,(W//s,H//s),interpolation=cv2.INTER_AREA)>0
# remplissage harmonique itératif
x=sl.copy();x[ml]=np.nan;w=(~ml).astype(np.float32);v=np.nan_to_num(x)
for sg in(24,12,6,3):
    f=cv2.GaussianBlur(np.where(ml,0,sl)*1.,(0,0),sg)/np.maximum(cv2.GaussianBlur(w,(0,0),sg),1e-4)
    v=np.where(ml,f,sl) if sg==24 else v
for _ in range(1500):
    b=cv2.blur(v,(3,3));v=np.where(ml,b,sl)
v=cv2.GaussianBlur(v,(0,0),2.2)
S_=cv2.resize(v,(W,H),interpolation=cv2.INTER_CUBIC)
np.save('S.npy',S_.astype(np.float32))
# 3. grain de la table, pris dans une zone sans carte
pa=det[1300:1960,2060:2640];pa=np.clip(pa,.85,1.12);print('grain',pa.std())
t=np.r_[np.c_[pa,pa[:,::-1]],np.c_[pa[::-1],pa[::-1,::-1]]];np.save('grain.npy',pa.astype(np.float32))
T=np.tile(t,(3,4))[:H,:W]
mm=cv2.GaussianBlur(np.maximum((m>0).astype(np.float32),c),(0,0),10);mm=np.clip(mm*2,0,1);mm=cv2.GaussianBlur(cv2.dilate(mm,np.ones((25,25))),(0,0),8)
D=np.clip(det,.8,1.15)*(1-mm)+T*mm
np.save('E.npy',(S_*D).astype(np.float32));cv2.imwrite('E.png',np.clip((S_*D/1.1)**(1/2.2),0,1)*255)
