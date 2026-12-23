"""Remplace l'impression d'un mockup photo en gardant sa lumière. On connaît l'ancien visuel à plat (A) et la photo (I) :
en chaque point de la page I = D + S x A (D : noirs levés par la brillance du papier, S : éclairement). On mesure D et S, on les applique au nouveau visuel.
Aucune ombre ni lumière n'est inventée."""
import cv2,numpy as np
Y=lambda x:x[...,0]*.114+x[...,1]*.587+x[...,2]*.299
def poly(u,v,n,m): return np.stack([np.polynomial.chebyshev.chebval(u,np.eye(n+1)[i])*np.polynomial.chebyshev.chebval(v,np.eye(m+1)[j]) for i in range(n+1) for j in range(m+1)],-1)
def lumiere(photo,warp,mask,U,V,S_=(8,3),D_=(5,3),pas=4,ridge=.3):
    i=Y(photo[::pas,::pas].astype(np.float32)/255);a=Y(warp[::pas,::pas].astype(np.float32)/255);m=mask[::pas,::pas]>250;u=np.clip(U[::pas,::pas],-1,1);v=np.clip(V[::pas,::pas],-1,1)
    m&=cv2.morphologyEx(a,cv2.MORPH_GRADIENT,np.ones((3,3)))<.05
    ps=poly(u[m],v[m],*S_);pd=poly(u[m],v[m],*D_);X=np.hstack([pd,ps*a[m][:,None]]);y=i[m];w=np.ones(len(y));R=ridge*np.eye(X.shape[1]);R[0,0]=R[pd.shape[1],pd.shape[1]]=0
    for _ in range(10):
        C=np.linalg.solve((X*w[:,None]).T@X+R,(X*w[:,None]).T@y);r=y-X@C;s=1.48*np.median(abs(r))+1e-4;w=1/(1+(r/(2.5*s))**2)
    k=pd.shape[1];D=np.clip((poly(u,v,*D_)@C[:k]),0,.6);S=np.clip(poly(u,v,*S_)@C[k:],.1,1.1);print('  %d points, écart type %.3f, D %.2f à %.2f, S %.2f à %.2f'%(len(y),s,D[m].min(),D[m].max(),S[m].min(),S[m].max()))
    yy,xx=np.mgrid[0:U.shape[0],0:U.shape[1]].astype(np.float32);f=lambda z:cv2.remap(z.astype(np.float32),xx/pas,yy/pas,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return f(D),f(S)
def pose(img,U,V):
    H,W=img.shape[:2];im=cv2.copyMakeBorder(img,60,60,60,60,cv2.BORDER_REPLICATE)
    return cv2.remap(im,(np.clip(U,-1.05,1.05)+1)/2*W+59.5,(np.clip(V,-1.05,1.05)+1)/2*H+59.5,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def grain(photo,zone,forme,force=1.0,graine=3):
    """un bruit de même force et de même finesse que celui de la photo, mesuré dans une zone unie"""
    z=photo[zone[1]:zone[3],zone[0]:zone[2]].astype(np.float32);g=Y(z-cv2.GaussianBlur(z,(0,0),5));et=g.std();r=(g[:,1:]*g[:,:-1]).mean()/max(et**2,1e-6)
    n=np.random.default_rng(graine).standard_normal(forme[:2]).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.45+.55*max(0,r));print('  grain',round(float(et),2),'corrélation',round(float(r),2));return (n/n.std()*min(et,3)*force)[...,None]
