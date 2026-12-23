import cv2,numpy as np
from swap import grain,Y
O=cv2.imread('s2_eau.png').astype(np.float32);BX=(764,684,2745,2068)  # boîte de la pile
C=np.float32((166,172,122))
def cadre(W,H,haut,cx,cy,out,q=90):
    """la pile entière dans un cadre donné : haut = part de la hauteur, (cx, cy) = son centre. La table se prolonge, rien n'est coupé."""
    s=haut*H/(BX[3]-BX[1]);tx=cx*W-s*(BX[0]+BX[2])/2;ty=cy*H-s*(BX[1]+BX[3])/2;M=np.float32([[s,0,tx],[0,s,ty]])
    src=cv2.GaussianBlur(O,(0,0),max(.01,.42/s*(s<1)))if s<.8 else O
    im=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);m=np.zeros(O.shape[:2],np.float32);m[60:-60,60:-60]=1;m=cv2.GaussianBlur(m,(0,0),130);m=m/m.max();m=np.clip((m-.52)/.4,0,1)
    a=cv2.warpAffine(m,M,(W,H))[...,None]
    # fond prolongé : la teinte des bords, très lissée
    f=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//8,H//8),interpolation=3),(0,0),W/8*.12),(W,H),interpolation=cv2.INTER_CUBIC);bord=np.float32([np.median(O[:150].reshape(-1,3),0)])[None]
    r=bord*(1.02-.07*np.linspace(0,1,H)[:,None,None])+grain(O[..., :].astype(np.uint8),(1000,120,1500,420),(H,W),1.,4)
    im=im*a+r*(1-a);cv2.imwrite(out+'.png',np.clip(im,0,255).astype(np.uint8))
cadre(2600,1400,.73,.605,.49,'H_cover');cadre(1700,1500,.55,.535,.42,'H_coverm');cadre(1200,1500,.515,.5,.40,'H_carte');cadre(1600,1300,.70,.505,.485,'H_c43')
