import cv2,numpy as np
from swap import grain
i5=cv2.imread('i5.jpg');Z=cv2.resize(i5[900:1700,3500:4400],None,fx=.6,fy=.6,interpolation=3);del i5
# la couverture à plat, plein cadre, autour du titre
k=520/72;c=cv2.imread('c1.png');c=c[round(21*k):round(616.28*k),round(21*k):round(440.53*k)];h,w=c.shape[:2];H=round(w*10/16);y=round(h*.455-H/2);v=cv2.resize(c[y:y+H],(2400,1500),interpolation=cv2.INTER_AREA).astype(np.float32)
v=v*.93+255*.03+grain(Z,(0,0,Z.shape[1],Z.shape[0]),(1500,2400),1.4,2);cv2.imwrite('couv.png',np.clip(v,0,255).astype(np.uint8))
def planche(rangs,W,out,marge,gap,fond=(212,222,228),larg=None,ss=2):
    """les livrables à plat : lumière égale partout, une seule ombre courte et douce, la même pour tous"""
    # rangs : listes de (pages) ; unité : la hauteur d'une page
    R=1692/2400;lw=lambda r:sum(R*len(p) for p in r);maxi=max(lw(r)+gap*(len(r)-1) for r in rangs);Ht=len(rangs)+gap*(len(rangs)-1);S=(W*ss)/(maxi+2*marge);HH=round((Ht+2*marge)*S);WW=W*ss
    b=np.full((HH,WW,3),fond,np.float32);al=np.zeros((HH,WW),np.float32);pose=[]
    for i,r in enumerate(rangs):
        g=(maxi-lw(r))/(len(r)-1) if len(r)>1 else 0;x=marge if len(r)>1 else (maxi-lw(r))/2+marge
        for p in r:
            for q,n in enumerate(p):
                X=round((x+q*R)*S);Yy=round((marge+i*(1+gap))*S);ww=round((x+(q+1)*R)*S)-X;hh=round(S);im=cv2.resize(cv2.imread('/home/claude/w/m3/t/a%02d.jpg'%n),(ww,hh),interpolation=cv2.INTER_AREA).astype(np.float32)
                if len(p)==2:  # le pli : une ombre étroite, à peine marquée
                    d=np.arange(ww)[::-1]/ww if q==0 else np.arange(ww)/ww;im*=(1-.13*np.exp(-d/.018)-.035*np.exp(-d/.10))[None,:,None]
                elif n==1: d=np.arange(ww)/ww;im*=(1-.10*np.exp(-((d-.022)/.006)**2)-.05*np.exp(-d/.008))[None,:,None]
                pose.append((X,Yy,im));al[Yy:Yy+hh,X:X+ww]=1
            x+=R*len(p)+g
    u=S/1000
    for dy,s,a in ((3,3,.22),(10,12,.13),(24,34,.09)):
        sh=cv2.warpAffine(al,np.float32([[1,0,dy*.4*u],[0,1,dy*u]]),(WW,HH));b*=(1-cv2.GaussianBlur(sh,(0,0),s*u)*a)[...,None]
    for X,Yy,im in pose: b[Yy:Yy+im.shape[0],X:X+im.shape[1]]=im*.955+8
    b=cv2.resize(b,(W,round(HH/ss)),interpolation=cv2.INTER_AREA);b+=grain(Z,(0,0,Z.shape[1],Z.shape[0]),b.shape[:2],1.3,7);cv2.imwrite(out,np.clip(b,0,255).astype(np.uint8));print(b.shape)
planche([[(1,),(24,),(2,3),(6,7)],[(14,15),(16,17),(10,11)]],2600,'planche.png',.27,.15)
planche([[(1,),(24,)],[(6,7)],[(16,17)]],1100,'planchem.png',.13,.10)
