import sys,time;from scene import *
KS_=.35;NL=12;TAB='#C3D9D3';PG_=PAGES;H_=21.0;a=lambda n:PG_+f'a{n:02d}.jpg'
es=lambda x:(lambda x:np.where(x<.5,2*x*x,1-(-2*x+2)**2/2))(np.clip(x,0,1));sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
T0,PAS,DU=.7,.62,1.5
def regle(**k):
    globals().update(k);globals()['DUREE']=T0+(NL-1)*PAS+DU+.8
regle()
W,H=1600,1000
def scene(t,base,h=1150):
    S=Scene();S.tx,S.k=base.tx,base.k;P=np.array([float(es((t-T0-k*PAS)/DU)) for k in range(NL)])
    o=S.obj(0,0,0,H_);nr=(1-sm(P*4)).sum();ng=sm((P-.75)*4).sum()
    ou=sm(P[0]);fe=sm(P[-1]);aR=.10+.35*ou;aL=.45-.35*fe;TR=.012+.34/NL*nr;TL=.012+.34/NL*ng;BR=.06+(.20+.24/NL*nr)*ou;BL=.06+(.20+.24/NL*ng)*(1-fe)
    xr,zr=profil(TR,aR,BR);xl,zl=profil(TL,aL,BL);g=np.linspace(0,1,80);z0=np.zeros(80)
    R=[k for k in range(NL) if P[k]<=0];G=[k for k in range(NL) if P[k]>=1]
    if R:
        i=S.tex(a(2*R[0]+1),h);S.cur(o,xr,zr,i,i);S.tranche(o,xr[-1],0,zr[-1],max(1,round(nr*.8)));S.capu(o,0,xr[-1],z0,np.interp(g*xr[-1],xr,zr),max(1,round(nr*.8)))
    if G:
        i=S.tex(a(2*G[-1]+2),h);S.cur(o,-xl,zl,i,i);S.tranche(o,-xl[-1],0,zl[-1],max(1,round(ng*.8)));S.capu(o,-xl[-1],0,z0,np.interp(g*xl[-1],xl,zl)[::-1],max(1,round(ng*.8)))
    for k in range(NL):
        if 0<P[k]<1: feuillet(S,o,P[k],xr,zr,xl,zl,S.tex(a(2*k+1),h),S.tex(a(2*k+2),h))
    cx=W_/2*(1-sm(P[0]))-W_/2*sm(P[-1]);return S,cx
def image(t,base,W=W,H=H,spp=4,sub=1,nl=4,na=3,**k):
    acc=0
    for j in range(sub):
        S,cx=scene(t+(j/sub-.5)*.32/30,base,h=round(1000*W/1600));cam=cam_dessus(cx,H_/2-1.5,49,W,H,incl=23)
        # la lumière reste fixe par rapport à la table ; le cadre glisse avec la brochure
        la=[.82,0,7.4,0,.82,-3.2-.82*H_/2+.8]
        acc=acc+S.rendu(W,H,cam,la,lin(TAB),spp=spp,nl=nl,na=na,gmode=1,gs=44*W/1600,seed=j,rl=4,ks=KS_,**k)
    return acc/sub
if __name__=='__main__':
    b=Scene();o=[]
    t0=time.time()
    for t in(.2,1.35,1.9,4.1,5.0,7.6,8.9,9.8): o.append(sortie(image(t,b,960,600),expo=1.02,grain=.008))
    print(DUREE,time.time()-t0);cv2.imwrite('f.png',np.vstack([np.hstack(o[i:i+2]) for i in range(0,8,2)]))
