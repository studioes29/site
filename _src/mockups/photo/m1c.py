import cv2,numpy as np,sys
from m1 import basis as B2,fit
from swap import lumiere,pose,grain
Z=np.load('m1.npz');ph=cv2.imread('m1.jpg');HH,WW=ph.shape[:2];w,h=1690,2398
COINS={8:[((0,0),(1852,384)),((0,h),(655,1409))],9:[]}
def carte(p):
    A,B=Z['A%d'%p],Z['B%d'%p]
    for a,b in COINS[p]: A=np.vstack([A,np.repeat([a],60,0)]);B=np.vstack([B,np.repeat([b],60,0)])
    u=A[:,0]/w*2-1;v=A[:,1]/h*2-1;X=B2(u,v,5);C=np.linalg.solve(X.T@X+1e-3*np.eye(X.shape[1]),X.T@B)
    e=np.hypot(*(X@C-B).T);print(p,'erreur médiane',np.median(e).round(2),'coins',e[-120::60].round(1) if COINS[p] else '')
    # carte inverse photo -> page : grille dense projetée puis interpolée
    n=700;gu,gv=np.meshgrid(np.linspace(-1.03,1.03,n),np.linspace(-1.03,1.03,n));Q=(B2(gu.ravel(),gv.ravel(),5)@C).reshape(n,n,2).astype(np.float32)
    x0,y0=np.floor(Q.reshape(-1,2).min(0)).astype(int);x1,y1=np.ceil(Q.reshape(-1,2).max(0)).astype(int)
    U=np.full((y1-y0,x1-x0),9,np.float32);V=U.copy()
    from scipy.interpolate import griddata
    s=4;gx,gy=np.meshgrid(np.arange(0,x1-x0,s),np.arange(0,y1-y0,s));P=Q.reshape(-1,2)[::3]-[x0,y0]
    f=lambda z:griddata(P,z.ravel()[::3],(gx,gy),method='linear',fill_value=9).astype(np.float32)
    R=lambda z:cv2.resize(z,(gx.shape[1]*s,gx.shape[0]*s),interpolation=cv2.INTER_LINEAR)
    # la carte est décalée d'un demi pas par le redimensionnement : on corrige en réinterpolant aux positions exactes
    yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32);U=cv2.remap(f(gu),xx/s,yy/s,cv2.INTER_LINEAR,borderValue=9);V=cv2.remap(f(gv),xx/s,yy/s,cv2.INTER_LINEAR,borderValue=9)
    return (x0,y0,x1,y1),U,V,C
if __name__=='__main__':
    R={}
    for p in (8,9):
        b,U,V,C=carte(p);x0,y0,x1,y1=b
        at=cv2.GaussianBlur(cv2.imread('at%d.png'%p),(0,0),.7);wp=pose(at,U,V);m=((abs(U)<=1)&(abs(V)<=1)).astype(np.uint8)*255
        D,S=lumiere(ph[y0:y1,x0:x1],wp,cv2.erode(m,np.ones((9,9))),U,V)
        R.update({'b%d'%p:b,'U%d'%p:U,'V%d'%p:V,'D%d'%p:D,'S%d'%p:S})
        re=(D[...,None]+S[...,None]*wp/255.)*255;v=ph[y0:y1,x0:x1].copy();v[m>0]=np.clip(re,0,255)[m>0];cv2.imwrite('r%d.jpg'%p,cv2.resize(v,None,fx=.5,fy=.5,interpolation=3))
    np.savez('m1s.npz',**R)
