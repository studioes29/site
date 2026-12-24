"""aperçus des formules : mêmes objets, même table, même lumière ; un écran pour la formule simple, deux pour le sur mesure. Effacer accueil/fm_*-800.webp avant de reconstruire le site : la construction ne refait pas un -800 déjà présent"""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/w/acc');from dev import dev
O='/home/claude/w/acc/o/';A='/home/claude/site/accueil/';W,H=1000,1600
def coupe(i):
    ys,xs=np.where(i[...,3]>8);return i[ys.min():ys.max()+1,xs.min():xs.max()+1]
def fond(c=(176,196,210)):
    p=cv2.imread('/home/claude/w/acc/t/pap.png',0).astype(np.float32);p=cv2.resize(p,(1700,1700),interpolation=3)[:H,:W];p-=cv2.GaussianBlur(p,(0,0),40)
    y,x=np.mgrid[0:H,0:W].astype(np.float32);l=1.10-.24*(x/W*.6+y/H*.4)
    return np.clip(np.array(c,np.float32)*l[...,None]*(1+p[...,None]/255*.22),0,255)
def pose(im,obj,cx,cy,l,rot,ep=1.):
    k=l/obj.shape[1];o=cv2.resize(obj,None,fx=k,fy=k,interpolation=3).astype(np.float32);h,w=o.shape[:2];o[...,:3]*=o[...,3:]/255
    M=cv2.getRotationMatrix2D((w/2,h/2),-rot,1);M[:,2]+=[cx-w/2,cy-h/2];o=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC);a=np.clip(o[...,3:]/255,0,1);m=a[...,0]
    for s,dx,dy,f in((3,2,4,.5),(16*ep,8*ep,16*ep,.42),(58*ep,26*ep,52*ep,.38)):
        q=cv2.resize(m,(W//4,H//4),interpolation=3);q=cv2.GaussianBlur(q,(0,0),max(.6,s/4),borderType=cv2.BORDER_CONSTANT);q=cv2.resize(q,(W,H));q=cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(W,H));im=im*(1-f*q[...,None]*np.array([.94,.97,1.]))
    return im*(1-a)+np.clip(o[...,:3],0,255)
L=lambda n,e=1.3:coupe(dev(O+n+'.npy','/tmp/_.png',e))
def sort(n,im):
    im=np.clip(im+np.random.default_rng(1).normal(0,1.1,(H,W,1)),0,255).astype(np.uint8);cv2.imwrite(A+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88]);cv2.imwrite(A+n+'-480.webp',cv2.resize(im,(480,768),interpolation=3),[cv2.IMWRITE_WEBP_QUALITY,84])
if __name__=='__main__':
    B=fond()
    sort('fm_vitrine',pose(B,L('o_pie'),490,690,800,-4))
    sort('fm_mesure',pose(pose(B,L('o_sou'),420,685,710,-4),L('t_sou',1.4),760,825,235,6,.7))
    sort('fm_outil',pose(B,L('t_flz',1.4),440,682,352,-6,.8))
    sort('fm_outils',pose(pose(B,L('o_pli'),405,680,640,-4),L('tel',1.4),715,790,212,6,.7))
