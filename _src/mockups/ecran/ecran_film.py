"""Pose un film de site sur l'écran de l'ordinateur : la pièce est calculée une fois, chaque image de l'écran l'éclaire de ses propres couleurs.
python3 ecran_film.py <passes> <images> <barre.png> <intensité> <sortie>"""
import cv2,numpy as np,json,sys,os,glob
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
LIN=np.array([x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in np.arange(256)/255],np.float32)
NX,NY=4,3
def charge(d): return np.load(d+'/piece.npy').astype(np.float32),np.stack([np.load(d+f'/z{k:02d}.npy').astype(np.float32) for k in range(NX*NY)])
class Rig:
    def __init__(s,d,barre,lum):
        global NX,NY
        NX,NY=json.load(open(d+'/grille.json')) if os.path.exists(d+'/grille.json') else (4,3)
        s.P,s.Z=charge(d);s.h,s.w=s.P.shape[:2];s.lum=lum;s.b=cv2.imread(barre) if barre!='-' else None
        c=np.float32(json.load(open(d+'/coins.json')));s.c=c   # bas gauche, bas droite, haut droite, haut gauche
        gx,gy=np.meshgrid((np.arange(128)+.5)/128*NX-.5,(np.arange(80)+.5)/80*NY-.5);gx=np.clip(gx,0,NX-1);gy=np.clip(gy,0,NY-1)
        s.W=np.float32([np.clip(1-abs(gx-k%NX),0,1)*np.clip(1-abs(gy-k//NX),0,1) for k in range(NX*NY)]);s.W/=s.W.sum((1,2),keepdims=True)
        S=3;m=np.zeros((s.h*S,s.w*S),np.uint8);k=np.float32(json.load(open(d+'/contour.json'))) if os.path.exists(d+'/contour.json') else c;cv2.fillConvexPoly(m,np.int32(np.round(k*S*16)),255,cv2.LINE_AA,4);s.M=cv2.GaussianBlur(cv2.resize(m,(s.w,s.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.5)[...,None]
        s.Zo=(s.Z*(1-s.M)[None]).reshape(NX*NY,-1);s.g=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),.6)[...,None]*1.7
    def image(s,im,grain=.0075,halo=.05):
        if s.b is not None: im=np.vstack([s.b if s.b.shape[1]==im.shape[1] else cv2.resize(s.b,(im.shape[1],round(s.b.shape[0]*im.shape[1]/s.b.shape[1]))),im])
        H,W=im.shape[:2];t=LIN[im];q=cv2.resize(t,(128,80),interpolation=cv2.INTER_AREA);c=np.einsum('kij,ijc->kc',s.W,q)   # couleur moyenne de chaque région
        A=(np.repeat(c,1,0)[:,None,:]*s.Zo.reshape(NX*NY,-1,3)).sum(0).reshape(s.h,s.w,3)
        sc=2.;X=cv2.getPerspectiveTransform(np.float32([[0,H],[W,H],[W,0],[0,0]]),s.c)
        lg=np.linalg.norm(s.c[1]-s.c[0]);r=W/lg
        if r>1.25: t=cv2.GaussianBlur(t,(0,0),.42*r)   # pas de moiré quand l'écran est réduit
        e=cv2.warpPerspective(t,X,(s.w,s.h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        x=s.P+A+s.M*np.maximum(e,0)*s.lum
        p=cv2.resize(x,(s.w//4,s.h//4),interpolation=cv2.INTER_AREA);k=min(p.shape[:2]);b=cv2.GaussianBlur(p,(0,0),k*.008)*.5+cv2.GaussianBlur(p,(0,0),k*.025)*.3+cv2.GaussianBlur(p,(0,0),k*.09)*.2;x=x*(1-halo)+cv2.resize(b,(s.w,s.h),interpolation=cv2.INTER_LINEAR)*halo
        k=.78;x=np.where(x>k,k+(1-k)*(1-np.exp(-(x-k)/(1-k))),np.maximum(x,0));y=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
        return (np.clip(y+s.g*grain*(.35+.65*(1-y.mean(-1,keepdims=True))),0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    d,src,barre,lum,out=sys.argv[1:6];R=Rig(d,barre,float(lum));F=sorted(glob.glob(src+'/*.jpg'));pas=int(sys.argv[6]) if len(sys.argv)>6 else 1;os.makedirs(out,exist_ok=True)
    for k in os.listdir(out): os.remove(out+'/'+k)
    def f(a): cv2.imwrite(f'{out}/{a[0]:04d}.jpg',R.image(cv2.imread(a[1])),[1,96])
    with ThreadPoolExecutor(2) as ex: list(ex.map(f,enumerate(F[::pas])))
    print(out,len(F[::pas]))
