import sys;from scene import *
from hero import lum
a=lambda n:PAGES+f'a{n:02d}.jpg'
C1,C2='c','d'
def pl(rang,W,H,larg,gx,gy,k,vers,h,q,incl=5,tab='#C9DCD6'):
    """les objets sont calés sur une grille : mêmes marges, mêmes écarts"""
    S=Scene();L=[]
    for r in rang:
        w=[W_ if len(x)==1 else 2*W_ for x in r];L.append((r,w,sum(w)))
    tot=max(l[2]+gx*(len(l[0])-1) for l in L);Y=0
    for r,w,s in L:
        g=(tot-s)/(len(r)-1) if len(r)>1 else 0;X=-tot/2 if len(r)>1 else -s/2
        for x,ww in zip(r,w):
            if x==(1,): ferme(S,X,Y,0,a(1),a(2),a(24),a(23),lift=.30,h=h)
            elif x==(24,): ferme_dos(S,X+W_,Y,0,a(24),a(23),lift=.30,h=h)
            else: n=x[0];ouvert(S,X+W_,Y,0,a(x[0]),a(x[1]),TG=.05+.012*n,TD=.05+.012*(24-n),h=h)
            X+=ww+g
        Y+=H_+gy
    hy=Y-gy;d=np.float64(Q.i2w([vers])[0]);la=[k,0,d[0],0,k,d[1]-k*hy/2]
    r=S.rendu(W//q,H//q,cam_dessus(0,hy/2,larg,W//q,H//q,incl=incl,dist=larg*3.2),la,lin(tab),spp=9 if q>1 else 25,nl=3,na=3,rl=3 if q>1 else 6,gmode=1,gs=W/q/larg*1.0*1.4,ks=.3)
    return sortie(r,expo=1.0,grain=.007)
if __name__=='__main__':
    q=2 if len(sys.argv)>1 else 1
    A=pl([[(1,),(24,),(2,3),(6,7)],[(14,15),(16,17),(10,11)]],2600,1340,114,4.5,5,.355,(1480,1040),900//q,q);cv2.imwrite('s/planche.png',A)
    B=pl([[(1,),(24,)],[(6,7)],[(16,17)]],1300,2560,39.5,4,4.4,.58,(1500,1000),1500//q,q);cv2.imwrite('s/planche-m.png',B)
