import ctypes as ct,numpy as np,cv2,os,io,contextlib
from concurrent.futures import ThreadPoolExecutor
with contextlib.redirect_stdout(io.StringIO()): import plate as Q
f32=ct.c_float;fp=ct.POINTER(f32)
class Obj(ct.Structure):_fields_=[(n,f32) for n in('tx','ty','c','s','z0','H')]+[(n,ct.c_int) for n in('cu0','ncu','cap0','ncap')]+[(n,f32) for n in('x0','x1','zm','ray')]
class Cur(ct.Structure):_fields_=[(n,ct.c_int) for n in('p0','n','texF','texB','mat')]+[(n,f32) for n in('x0','x1','z0','z1','uoff','ulen')]
class Cap(ct.Structure):_fields_=[('x0',f32),('x1',f32),('n',ct.c_int),('o',ct.c_int),('ns',f32)]
class Tex(ct.Structure):_fields_=[('w',ct.c_int),('h',ct.c_int),('d',ct.c_void_p)]
class Sc(ct.Structure):_fields_=[('C',f32*3),('M',f32*9),('lens',f32),('foc',f32),('W',ct.c_int),('H',ct.c_int),('spp',ct.c_int),('nl',ct.c_int),('na',ct.c_int),('L',f32*3),('lr',f32),('A',f32),('sun',f32*3),('sky',f32*3),('tab',f32*3),('Hw',f32*9),('la',f32*6),('pw',ct.c_int),('ph',ct.c_int),('S',fp),('G',fp),('gw',ct.c_int),('gh',ct.c_int),('gs',f32),('gmode',ct.c_int),('gain',f32),('nobj',ct.c_int),('o',ct.POINTER(Obj)),('cu',ct.POINTER(Cur)),('cap',ct.POINTER(Cap)),('px',fp),('pz',fp),('pu',fp),('nx',fp),('nz',fp),('cl',fp),('ch',fp),('tx',ct.POINTER(Tex)),('ks',f32),('rough',f32),('trans',f32),('seed',ct.c_int)]
lib=ct.CDLL(os.path.dirname(os.path.abspath(__file__))+'/r.so')
D_=os.path.dirname(os.path.abspath(__file__))+'/'
PAD=700  # la lumière se prolonge au-delà du bord de la photo
_s=np.load(D_+'S.npy');_s=_s/1.0;S0=np.power(_s,1.28)
S_=np.ascontiguousarray(np.pad(S0,PAD,mode='edge'));_b=cv2.GaussianBlur(S_,(0,0),25);_m=np.ones_like(S0);_m=cv2.GaussianBlur(np.pad(_m[30:-30,30:-30],PAD+30),(0,0),12);S_=np.ascontiguousarray(S_*_m+_b*(1-_m))
G_=np.ascontiguousarray(np.pad(np.clip(np.load(D_+'G.npy'),.85,1.12),PAD,mode='reflect'));HP=np.float64([[1,0,PAD],[0,1,PAD],[0,0,1]])@Q.Hw;PG=np.ascontiguousarray(np.load(D_+'grain.npy'))
lin=lambda h:tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
P_=lambda a:np.ascontiguousarray(a,np.float32).ctypes.data_as(fp)
PAGES='/home/claude/w/m3/t/'
class Scene:
    def __init__(s): s.o=[];s.cu=[];s.cap=[];s.px=[];s.pz=[];s.pu=[];s.nx=[];s.nz=[];s.cl=[];s.ch=[];s.tx=[];s.k={}
    def tex(s,im,h=None):
        k=(im,h) if isinstance(im,str) else None
        if k in s.k:return s.k[k]
        a=cv2.cvtColor(cv2.imread(im),cv2.COLOR_BGR2RGB) if isinstance(im,str) else im
        if h and a.shape[0]>h:a=cv2.resize(a,(round(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA)
        s.tx.append(np.ascontiguousarray(a));s.k[k or len(s.tx)+1e6]=len(s.tx)-1;return len(s.tx)-1
    def obj(s,tx,ty,rot,H,z0=0): s.o.append(dict(tx=tx,ty=ty,r=np.radians(rot),H=H,z0=z0,cu=[],cap=[]));return s.o[-1]
    def cur(s,o,x,z,F=0,B=0,mat=0,u0=0,ul=1):
        x=np.asarray(x,float);z=np.asarray(z,float);d=np.hypot(np.diff(x),np.diff(z));u=np.r_[0,np.cumsum(d)];u/=u[-1]
        tx,tz=np.gradient(x,u,edge_order=1),np.gradient(z,u,edge_order=1);l=np.hypot(tx,tz)+1e-9
        o['cu'].append((x,z,u,-tz/l,tx/l,F,B,mat,u0,ul))
    def tranche(s,o,x,z0,z1,ns): s.cur(o,[x,x],[z0,z1],mat=1,ul=ns)
    def capu(s,o,x0,x1,lo,hi,ns): o['cap'].append((x0,x1,np.asarray(lo,float),np.asarray(hi,float),ns))
    def rendu(s,W,H,cam,la,tab,spp=4,nl=2,na=2,lens=0,foc=100,Lh=68,lr=.034,A=.27,gain=1.12,sun=(1.06,1,.90),sky=(.95,1,1.07),gmode=0,gs=60,ks=.5,rough=.42,trans=.22,seed=0,rl=4,parts=False):
        cu,ca,ob=[],[],[];px,pz,pu,nx,nz,cl,ch=[],[],[],[],[],[],[]
        for o in s.o:
            c0,k0=len(cu),len(ca)
            for x,z,u,a,b,F,B,m,u0,ul in o['cu']:
                cu.append(Cur(len(px),len(x),F,B,m,x.min()-1e-3,x.max()+1e-3,z.min()-1e-3,z.max()+1e-3,u0,ul));px+=list(x);pz+=list(z);pu+=list(u);nx+=list(a);nz+=list(b)
            for x0,x1,l,h,ns in o['cap']: ca.append(Cap(x0,x1,len(l),len(cl),ns));cl+=list(l);ch+=list(h)
            K=cu[c0:];ob.append(Obj(o['tx'],o['ty'],np.cos(o['r']),np.sin(o['r']),o['z0'],o['H'],c0,len(cu)-c0,k0,len(ca)-k0,min(k.x0 for k in K),max(k.x1 for k in K),max(k.z1 for k in K)+.01,o.get('ray',0)))
        c=Sc();keep=[]
        def arr(t,l): a=(t*max(1,len(l)))(*l);keep.append(a);return a
        def fl(l): a=np.ascontiguousarray(l if len(l) else [0],np.float32);keep.append(a);return a.ctypes.data_as(fp)
        C,M=cam;c.C[:]=C;c.M[:]=list(np.ravel(M));c.lens=lens;c.foc=foc;c.W,c.H,c.spp,c.nl,c.na=W,H,spp,nl,na
        # la lampe suit la même transformation que la lumière
        la=np.float64(la).reshape(2,3);LI=np.linalg.inv(np.r_[la,[[0,0,1]]]);e=np.sqrt(abs(np.linalg.det(LI[:2,:2])));lp=LI@[-47.58,-66.42,1]
        c.L[:]=(lp[0],lp[1],Lh*e);c.lr=lr;c.A=A;c.gain=gain;c.sun[:]=sun;c.sky[:]=sky;c.tab[:]=tab;c.Hw[:]=list(HP.ravel()/HP[2,2]);c.la[:]=list(la.ravel())
        c.pw,c.ph=S_.shape[1],S_.shape[0];c.S=S_.ctypes.data_as(fp);g=G_ if gmode==0 else PG;c.G=g.ctypes.data_as(fp);c.gw,c.gh,c.gs,c.gmode=g.shape[1],g.shape[0],gs,gmode
        c.nobj=len(ob);c.o=arr(Obj,ob);c.cu=arr(Cur,cu);c.cap=arr(Cap,ca);c.px,c.pz,c.pu,c.nx,c.nz,c.cl,c.ch=map(fl,(px,pz,pu,nx,nz,cl,ch));c.tx=arr(Tex,[Tex(t.shape[1],t.shape[0],t.ctypes.data) for t in s.tx] or [Tex()]);c.ks,c.rough,c.trans,c.seed=ks,rough,trans,seed
        out,amb,sm=(np.zeros((H,W,3),np.float32) for _ in range(3));gb=np.zeros((H,W,8),np.float32);n=2;B=np.linspace(0,H,17).astype(int)
        with ThreadPoolExecutor(n) as ex:
            list(ex.map(lambda i:lib.rend(ct.byref(c),int(B[i]),int(B[i+1]),P_(out),P_(amb),P_(gb)),range(16)))
            list(ex.map(lambda i:lib.lisse(W,H,rl,P_(amb),P_(gb),P_(sm),int(B[i]),int(B[i+1])),range(16)))
        r=out+sm*gb[...,:3];return (r,out,sm,gb) if parts else r
def cam_photo(x0,y0,ech):
    """l'appareil de la photo d'origine ; x0,y0 = coin du cadre dans la photo, ech = pixels photo par pixel image"""
    F=np.diag([1,1,-1.]);C=F@Q.C;M=F@Q.R.T@np.linalg.inv(Q.K)@np.float64([[ech,0,x0],[0,ech,y0],[0,0,1]]);return C,M
def cam_dessus(cx,cy,larg,W,H,incl=12,dist=150):
    """au-dessus de la table, incliné de incl degrés ; larg = largeur vue au centre, en cm"""
    a=np.radians(incl);fwd=np.float64([0,-np.sin(a),-np.cos(a)]);r=np.float64([1,0,0]);d=np.cross(fwd,r);d=d if d[1]>0 else -d;C=np.float64([cx,cy,0])-fwd*dist;k=larg/W/dist
    return C,np.c_[r*k,d*k,fwd-(r*W/2+d*H/2)*k]
def sortie(r,expo=1.,grain=.010,seed=1,sat=1.):
    x=np.maximum(r*expo,0);k=.80;x=np.where(x>k,k+(1-k)*(1-np.exp(-(x-k)/(1-k))),x)  # épaule douce, rien ne crame
    if sat!=1: g=(x*np.float32([.2126,.7152,.0722])).sum(-1,keepdims=True);x=np.maximum(g+(x-g)*sat,0)
    y=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
    if grain: y=y+np.random.default_rng(seed).normal(0,1,y.shape[:2]).astype(np.float32)[...,None]*grain
    return (np.clip(y,0,1)*255+.5).astype(np.uint8)[...,::-1]
W_,H_=14.8,21.0
def profil(T,a,B,n=40,L=W_):
    """dessus d'un bloc de pages : monte depuis la pliure, se bombe, retombe vers la gouttière extérieure"""
    x=np.r_[0,np.geomspace(.03,L,n)];z=T*(1-np.exp(-x/a))+B*(x/2.4)*np.exp(1-x/2.4)
    s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))];X=np.interp(L,s,x) if s[-1]>L else x[-1];k=x<X;x=np.r_[x[k],X];return x,T*(1-np.exp(-x/a))+B*(x/2.4)*np.exp(1-x/2.4)
def ferme(S,tx,ty,rot,couv,p2,dos,p3,T=.34,lift=.42,z0=0,h=None,W_=14.8,H_=21.0,ns=9):
    """brochure fermée, couverture un peu entrouverte"""
    o=S.obj(tx,ty,rot,H_,z0);x,z=profil(T,min(.10,T*.4),.05*min(1,T/.3),L=W_);zl=np.zeros_like(x)
    t=[S.tex(p,h) for p in(couv,p2,p3,dos)]
    S.cur(o,x,z,t[2],t[2]);S.tranche(o,x[-1],.0,z[-1],ns);g=np.linspace(0,x[-1],80);S.capu(o,0,x[-1],np.zeros(80),np.interp(g,x,z),ns)
    # la couverture épouse le bloc, arrondie à la pliure, puis s'entrouvre vers l'extérieur
    q=np.linspace(0,np.pi/2,9);xr=.17*(1-np.cos(q))-.05;zr=(T+.035)*np.sin(q)
    xs=np.r_[.2,.3,.45,.7,np.linspace(1,W_,34)];zs=T*(1-np.exp(-np.maximum(xs,.12)/.10))+.05*(xs/2.4)*np.exp(1-xs/2.4)+.035+lift*np.clip((xs-.6)/(W_-.6),0,1)**2.1
    xc=np.r_[xr,xs];zc=np.r_[zr,zs]
    d=np.hypot(np.diff(xc),np.diff(zc)).sum();S.cur(o,xc,zc,t[0],t[1],mat=2);return o
def ouvert(S,tx,ty,rot,g_,d_,TG=.2,TD=.2,B=.42,z0=0,h=None,W_=14.8,H_=21.0):
    """brochure ouverte sur une double page (g_, d_)"""
    o=S.obj(tx,ty,rot,H_,z0);a,b=S.tex(g_,h),S.tex(d_,h);x,z=profil(TD,.45,B,L=W_);S.cur(o,x,z,b,b);S.tranche(o,x[-1],0,z[-1],6);g=np.linspace(0,x[-1],80);S.capu(o,0,x[-1],np.zeros(80),np.interp(g,x,z),6)
    x,z=profil(TG,.45,B,L=W_);S.cur(o,-x,z,a,a);S.tranche(o,-x[-1],0,z[-1],6);S.capu(o,-x[-1],0,np.zeros(80),np.interp(g,x,z)[::-1],6);return o

def pose(px,py,rot,z=0,W_=14.8,H_=21.0):
    """coin (pliure, haut) d'une brochure fermée dont le centre tombe au pixel (px, py) de la photo"""
    c=Q.i2w([[px,py]])[0];r=np.radians(rot);return c[0]-(np.cos(r)*W_/2-np.sin(r)*H_/2),c[1]-(np.sin(r)*W_/2+np.cos(r)*H_/2)
def ferme_dos(S,tx,ty,rot,dos,p23,T=.34,lift=.14,z0=0,h=None,**k):
    """brochure fermée vue de dos : la pliure est à droite. (tx, ty) = pliure, haut"""
    n=len(S.o);ferme(S,tx,ty,rot,dos,p23,dos,p23,T=T,lift=lift,z0=z0,h=h,**k);o=S.o[n]
    o['cu']=[(-x,z,u,-a,b,(B if m!=1 else F),(F if m!=1 else B),m,u0,ul) for x,z,u,a,b,F,B,m,u0,ul in o['cu']]
    o['cu']=[(x,z,u,-a,-b,F,B,m,u0,ul) if m!=1 else (x,z,u,a,b,F,B,m,u0,ul) for x,z,u,a,b,F,B,m,u0,ul in o['cu']]
    o['cap']=[(-x1,-x0,l[::-1],h_[::-1],ns) for x0,x1,l,h_,ns in o['cap']];return o
def pose_dos(px,py,rot,W_=14.8,H_=21.0):
    c=Q.i2w([[px,py]])[0];r=np.radians(rot);return c[0]+(np.cos(r)*W_/2+np.sin(r)*H_/2),c[1]+(np.sin(r)*W_/2-np.cos(r)*H_/2)
def feuillet(S,o,p,xr,zr,xl,zl,F,B,n=44,av=.45):
    """feuillet en vol : le bord part devant, la pliure suit ; il quitte et rejoint exactement les pages posées"""
    s=np.r_[np.linspace(0,1.2,12)[:-1],np.linspace(1.2,W_,n)]
    def ang(x,z):
        q=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))];m=(q[1:]+q[:-1])/2;return np.interp((s[1:]+s[:-1])/2,m,np.arctan2(np.diff(z),np.diff(x)))
    sm=(s[1:]+s[:-1])/2/W_;a=np.clip(p*(1+av)-av*(1-sm),0,1);a=a*a*(3-2*a)
    tR,tL=ang(xr,zr),np.pi-ang(xl,zl);th=tR+(tL-tR)*a;d=np.diff(s);x=np.r_[0,np.cumsum(np.cos(th)*d)];z=np.r_[0,np.cumsum(np.sin(th)*d)]
    e=.03*np.clip(s/.6,0,1);S.cur(o,x,np.maximum(z,0)+e+.004,F,B,mat=2)

def feuille(S,tx,ty,rot,w,h_,F,B=None,z0=0,h=None,coins=(.05,.08),creux=.10,ray=0,pli=None,axe='x'):
    """feuille posée à plat : elle n'est jamais tout à fait plane. coins = hauteur des bords gauche et droit ; pli = position d'un pli marqué"""
    o=S.obj(tx,ty,rot,h_,z0);x=np.linspace(0,w,41);t=x/w;z=.012+coins[0]*np.clip(1-t/.45,0,1)**2.2+coins[1]*np.clip((t-.55)/.45,0,1)**2.2
    if pli is not None: z=.012+creux*np.sin(np.pi*np.clip(np.where(t<pli,t/pli,(t-pli)/(1-pli)),0,1))**.8+coins[0]*np.clip(1-t/.3,0,1)**2+coins[1]*np.clip((t-.7)/.3,0,1)**2
    a=S.tex(F,h);b=S.tex(B,h) if B is not None else a;S.cur(o,x,z,a,b);o['ray']=ray;return o
def plie(S,tx,ty,rot,w,h_,couv,int_g,int_d,dos,z0=0,h=None,ouv=1.6):
    """dépliant à un pli, fermé, qui bâille : panneau du dessous, panneau de couverture relevé"""
    o=S.obj(tx,ty,rot,h_,z0);t=[S.tex(p,h) for p in(couv,int_g,int_d,dos)];x=np.linspace(0,w,40);u=x/w
    S.cur(o,x,.015+.05*u**2,t[2],t[3]);S.cur(o,x,.03+.10*(1-np.exp(-x/.25))+ouv*u**1.25*(1-.18*u),t[0],t[1],mat=2);return o
_TEL={}
def etat(a,w,hb):
    """barre d'état : prolonge la couleur du haut de la page, heure à gauche, réseau et batterie à droite"""
    from PIL import Image as I,ImageDraw as Dr,ImageFont as Fo
    c=tuple(int(v) for v in np.median(a[2:8].reshape(-1,3),0));e=(20,18,22) if sum(c)>420 else (250,250,250);z=2;im=I.new('RGB',(w*z,hb*z),c);d=Dr.Draw(im);u=w*z/390
    d.text((52*u,25*u),'9:41',font=Fo.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(14.5*u)),fill=e,anchor='mm')
    for i in range(4): d.rounded_rectangle((305*u+i*5*u,(30-3*i-3)*u,305*u+i*5*u+3.2*u,30.5*u),1*u,fill=e)
    d.rounded_rectangle((333*u,19*u,357*u,31*u),3.6*u,outline=e,width=int(1.2*u));d.rounded_rectangle((335*u,21*u,352*u,29*u),2*u,fill=e);d.rounded_rectangle((358.4*u,23*u,360*u,27*u),.8*u,fill=e)
    return np.array(im.resize((w,hb),3))
def ecran_tel(img,k=3,bord=(16,14,18),barre=True):
    """capture 390 × 844 (ou plus grande) posée dans la vitre : bord noir, coins de l'écran, pastille"""
    a=cv2.cvtColor(cv2.imread(img),4) if isinstance(img,str) else img;w,h=390*k,844*k;hb=47*k if barre else 0;a=cv2.resize(a[:int(a.shape[1]*(h-hb)/w)],(w,h-hb),interpolation=3);a=np.vstack([etat(a,w,hb),a]) if barre else a;m=int(12*k);r=int(47*k)
    o=np.zeros((h+2*m,w+2*m,3),np.float32);o[:]=bord;yy,xx=np.mgrid[0:h,0:w];d=np.hypot(np.maximum(np.maximum(r-xx,xx-w+1+r),0),np.maximum(np.maximum(r-yy,yy-h+1+r),0));al=np.clip(r-d+.5,0,1)[...,None]
    o[m:m+h,m:m+w]=a*al+o[m:m+h,m:m+w]*(1-al);p=(int(62*k),int(18*k));cv2.rectangle(o,(m+w//2-p[0]+p[1],m+int(11*k)),(m+w//2+p[0]-p[1],m+int(11*k)+2*p[1]),(8,8,9),-1)
    for s in(-1,1): cv2.circle(o,(m+w//2+s*(p[0]-p[1]),m+int(11*k)+p[1]),p[1],(8,8,9),-1,16)
    return o.astype(np.uint8)
def telephone(S,tx,ty,rot,img,z0=0,h=None,w=7.15,ep=.80,metal='#8E8A92'):
    """téléphone posé à plat : la tranche est faite de couches aux coins arrondis, la vitre par-dessus"""
    v=ecran_tel(img) if isinstance(img,str) else img;H=w*v.shape[0]/v.shape[1];r=1.18;n=22
    m=np.zeros((8,8,3),np.uint8);m[:]=[int(metal[i:i+2],16) for i in(1,3,5)];noir=np.zeros((8,8,3),np.uint8);noir[:]=(20,19,22)
    for i in range(n):
        t=i/(n-1);e=.055*(1-np.sin(np.pi*min(1,max(0,(t*1.0)))))**2*2   # tranche légèrement bombée
        o=S.obj(tx+np.cos(np.radians(rot))*e-np.sin(np.radians(rot))*e,ty+np.sin(np.radians(rot))*e+np.cos(np.radians(rot))*e,rot,H-2*e,z0);x=np.linspace(0,w-2*e,3);k=S.tex(m if .06<t<.93 else noir);S.cur(o,x,np.full(3,.02+t*(ep-.03)),k,k);o['ray']=r-e
    o=S.obj(tx,ty,rot,H,z0);x=np.linspace(0,w,3);k=S.tex(v,h);S.cur(o,x,np.full(3,ep),k,k,mat=3);o['ray']=r;return H
