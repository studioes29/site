import sys;from scene import *
from hero import lum
P='/home/claude/w/pr/'
def pl(a,b): return a
# bannière et carte : deux objets, l'un devant l'autre, toujours dans la zone libre
F={'cover':(2600,1400,4350/2600,-1020,-112,(1870,1000),(2270,1090),(1860,960,.68,(1530,930))),
   'cover-m':(1700,1500,3080/1700,125,-360,(1790,960),(2190,1060),(1800,930,.74,(1500,930))),
   'cover-43':(1600,1300,2340/1600,770,60,(1740,1000),(2140,1100),(1930,1040,.84,(1520,960))),
   'carte':(1000,1600,1780/1000,1095,-38,(1735,835),(2020,1160),(1900,1000,.74,(1520,960)))}
def brochures(n,H,S,p1,p2):
    a=lambda i:P+f'{n}/a{i:02d}.jpg';N={'e26':24,'e25':44,'mar':24,'sou':32,'atr':24,'pps':32}[n];T=.34 if N<30 else .42 if N<40 else .52;k=dict(T=T,W_=14.8,H_=H)
    ferme_dos(S,*pose_dos(*p2,-65,H_=H),-65,a(N),a(N-1),lift=.14,**k);ferme(S,*pose(*p1,-48,H_=H),-48,a(1),a(2),a(N),a(N-1),z0=T+.13,lift=.55,**k)
def e26(S,p1,p2,f): brochures('e26',20.97,S,p1,p2)
def e25(S,p1,p2,f): brochours=brochures('e25',21.14,S,p1,p2)
def mar(S,p1,p2,f): brochures('mar',21.0,S,p1,p2)
def sou(S,p1,p2,f): brochures('sou',20.97,S,p1,p2)
def atr(S,p1,p2,f): brochures('atr',21.0,S,p1,p2)
def pps(S,p1,p2,f): brochures('pps',20.99,S,p1,p2)
def centre(px,py,rot,w,h): return pose(px,py,rot,W_=w,H_=h)
def f26(S,p1,p2,f):
    d=P+'f26/';im=cv2.cvtColor(cv2.imread(d+'dehors.png'),4);m=cv2.cvtColor(cv2.imread(d+'menu.png'),4);k={'cover':.98,'cover-m':.86,'cover-43':1.04,'carte':.80}[f];dx,dy={'cover':(22,-150),'cover-m':(-20,-90),'carte':(95,-130)}.get(f,(20,-60))
    c=((p1[0]+p2[0])/2+dx,(p1[1]+p2[1])/2+dy);u,v=(0,-150) if f=='carte' else (30,-90);feuille(S,*centre(c[0]+u,c[1]+v,-40,29.6*k,14.8*k),-40,29.6*k,14.8*k,m,pli=.5,creux=.35,coins=(.15,.35))
    u,v=(20,330) if f=='carte' else (-120,210);plie(S,*centre(c[0]+u,c[1]+v,-52,14.8*k,14.8*k),-52,14.8*k,14.8*k,im[:,905:],m[:,:900],m[:,900:],im[:,:895],z0=.42,ouv=1.5)
def f25(S,p1,p2,f):
    d=P+'f25/';im=cv2.cvtColor(cv2.imread(d+'dehors.png'),4);m=cv2.cvtColor(cv2.imread(d+'dedans.png'),4);k={'cover':1.0,'cover-m':1.0,'cover-43':1.0,'carte':1.0}[f];w=14.8*k
    c=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2);r0=-46;tx,ty=pose(c[0]-140-{'cover-43':20,'carte':-75,'cover':-10}.get(f,0),c[1]-190-{'cover':55,'cover-m':20}.get(f,0),r0,W_=w,H_=w)
    feuille(S,tx,ty,r0,w,w,m[:,897:],coins=(.05,.1));feuille(S,tx,ty,r0,w,w,m[:,:898],coins=(.10,.30),z0=.05)
    r=np.radians(r0);x,y=(.16 if f=='carte' else .37)*w,.72*w;tx,ty=tx+np.cos(r)*x-np.sin(r)*y,ty+np.sin(r)*x+np.cos(r)*y
    plie(S,tx,ty,r0-6.6,w,w,im[:,905:],im[:,:895],im[:,:895],im[:,:895],z0=.40,ouv=1.3)
def ssi(S,p1,p2,f):
    """La Soute vue par son site : la brochure dessous, le téléphone posé en travers"""
    k=1.18;c=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2);a=lambda i:P+f'sou/a{i:02d}.jpg';ox={'carte':-20}.get(f,-10)
    ferme(S,*pose(c[0]-215+ox,c[1]-50,-47,H_=20.97),-47,a(1),a(2),a(32),a(31),z0=0,lift=.45,T=.42,H_=20.97)
    H=7.15*k*(844+24)/(390+24);x,y=pose(c[0]+275+ox,c[1]+85,-57,W_=7.15*k,H_=H);telephone(S,x,y,-57,P+'sou/tel.png',z0=.95,w=7.15*k,h=1500)
def pie(S,p1,p2,f):
    d=P+'pie/';c=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2);k={'cover':1.42,'cover-m':1.40,'cover-43':1.45,'carte':1.22}[f];ox,oy={'carte':(40,-60),'cover':(-20,-40)}.get(f,(-20,-20));c=(c[0]+ox,c[1]+oy)
    at=lambda px,py,rot,w,h:pose(px,py,rot,W_=w,H_=h)
    feuille(S,*at(c[0]-250,c[1]-215,-43,17.4*k,5.9*k),-43,17.4*k,5.9*k,d+'cc_v.jpg',pli=.5,creux=.25,coins=(.12,.25),h=700)
    feuille(S,*at(c[0]-215,c[1]+75,-60,8.5*k,5.5*k),-60,8.5*k,5.5*k,d+'cv2.jpg',coins=(.03,.05),z0=.02,h=800)
    feuille(S,*at(c[0]-130,c[1]+235,-47,8.5*k,5.5*k),-47,8.5*k,5.5*k,d+'cv1.jpg',coins=(.04,.10),z0=.14,h=800)
    H=7.15*k*(844+24)/(390+24);x,y=at(c[0]+290,c[1]+95,-55,7.15*k,H);telephone(S,x,y,-55,d+'tel.png',z0=.42,w=7.15*k,h=1500)
KS={'sou':.10,'pps':.20}  # encre mate : le bleu nuit reste bleu nuit au soleil
import os as _o
PR={'pps':(pps,_o.environ.get('TAB','#DE8B78')),'ssi':(ssi,'#E9DFA6'),'pie':(pie,'#DCCBDA'),'atr':(atr,'#EBCBD3'),'sou':(sou,'#24275F'),'mar':(mar,'#C3D9D3'),'e26':(e26,'#CBDDE8'),'e25':(e25,'#DDE6CB'),'f26':(f26,'#F0D2BE'),'f25':(f25,'#C4CBE0')}
def rend(n,noms=None,q=1):
    f,tab=PR[n];out=[]
    for m,(W,H,e,x,y,p1,p2,l) in F.items():
        if noms and m not in noms: continue
        S=Scene();f(S,p1,p2,m);r=S.rendu(W//q,H//q,cam_photo(x,y,e*q),lum(*l),lin(tab),spp=9 if q>1 else 25,nl=2,na=2,rl=3 if q>1 else 6,ks=KS.get(n,.36),gmode=1,gs=62)
        im=sortie(r,expo=1.02,grain=.009);os.makedirs(f's_{n}',exist_ok=True);cv2.imwrite(f's_{n}/{m}.png',im);out.append(im)
    return out
if __name__=='__main__':
    q=int(sys.argv[1]);L=[]
    for n in sys.argv[2:]:
        o=rend(n,q=q);h=430;L.append(np.hstack([cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=3) for i in o]))
    cv2.imwrite('hf.png',np.vstack(L))
