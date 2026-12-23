import cv2,numpy as np,sys
from m1 import basis as B2
from m1c import carte,COINS
from swap import *
ph=cv2.imread('m1.jpg');HH,WW=ph.shape[:2];Z=np.load('m1s.npz')
def contour(C,n=400,k=4):
    t=np.linspace(-1,1,n);o=np.ones(n);P=np.vstack([B2(t,-o,5)@C,B2(o,t,5)@C,B2(t[::-1],o,5)@C,B2(-o,t[::-1],5)@C]);return P
def masque(P,b):
    x0,y0,x1,y1=b;k=4;m=np.zeros(((y1-y0),(x1-x0)),np.uint8);cv2.fillPoly(m,[np.round((P-[x0,y0])*256).astype(np.int32)],255,cv2.LINE_AA,8);return m.astype(np.float32)[...,None]/255
def imprime(g,d,teinte=(133,136,80)):
    v=ph.astype(np.float32)
    teal=np.float32(teinte)
    # la couverture (bande sombre sous les pages) prend la couleur du dos de la brochure ; le sol sombre aussi
    L=Y(v)/255
    M=np.zeros((HH,WW),np.uint8)
    for p,f in ((8,g),(9,d)):
        b=Z['b%d'%p];x0,y0,x1,y1=b;U,V,D,S=[Z[k+str(p)] for k in 'UVDS'];_,_,_,C=0,0,0,Cs[p]
        im=cv2.resize(cv2.imread(f),(1690,2398),interpolation=cv2.INTER_AREA);im=cv2.GaussianBlur(im,(0,0),.6)
        w=pose(im,U,V).astype(np.float32);m=masque(contour(C),b)
        n=(D[...,None]*255+S[...,None]*w)+grain(ph,(3500,500,4300,900),w.shape[:2],.55)
        z=v[y0:y1,x0:x1];z[:]=z*(1-m)+n*m;M[y0:y1,x0:x1]=np.maximum(M[y0:y1,x0:x1],(m[...,0]*255).astype(np.uint8))
    return np.clip(v,0,255).astype(np.uint8),M
Cs={p:carte(p)[3] for p in (8,9)}
if __name__=='__main__':
    T='/home/claude/w/m3/t/a%02d.jpg'
    for n,(g,d) in {'a':(6,7),'b':(10,11),'c':(16,17)}.items():
        v,M=imprime(T%g,T%d);cv2.imwrite('h_%s.png'%n,v);cv2.imwrite('M.png',M)
        cv2.imwrite('h_%s.jpg'%n,cv2.resize(v[250:2850,300:4300],(1500,975),interpolation=cv2.INTER_AREA))
