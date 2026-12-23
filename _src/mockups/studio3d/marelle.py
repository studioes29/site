import sys; sys.path.insert(0,'/home/claude/site/_src/mockups/studio3d')
from lib3d import *
A=lambda n:'t/a%02d.jpg'%n
B=lambda n:'t/b%02d.jpg'%n
q=float(sys.argv[1]); quoi=sys.argv[2:]
EAU='#6FA8A2'; SABLE='#DDD6C8'
def S(w,h,spp=72): scene(int(w*q),int(h*q),32 if q<.6 else spp)
def nouv(g,d,x,y,r,**k): pose(ouverte(A(g),A(d),leve_d=.05,leve_g=.035,**k),x,y,0,rot=r,cy=1.05)
def couv(x,y,r,z=0,**k): return pose(ferme(A(1),dos=A(24),**k),x,y,z,rot=r,cx=.74,cy=1.05)
def anc(g,d,x,y,r): pose(ouverte(B(g),B(d),w=1.09,h=2.14,leve_d=.045,leve_g=.03),x,y,0,rot=r,cy=1.07)
LUM=dict(force=1.16,ciel=.36)
def hero():
    S(2600,1400); fond(EAU); lumiere(**LUM)
    nouv(6,7,-.98,.5,-6); couv(1.98,-.06,7); nouv(16,17,4.3,.75,-8)
    camera((.75,-3.3,7.6),(.75,.12,0),50,f=11,net=(.9,.1,.05))
def carte():
    S(1200,1500); fond(EAU); lumiere(**LUM)
    nouv(6,7,.95,1.28,-9); couv(-.32,-.92,8)
    camera((.1,-3.2,7.4),(.1,-.02,0),64,f=11,net=(-.2,-.6,.05))
def coverm():
    S(1700,1500); fond(EAU); lumiere(**LUM)
    nouv(6,7,1.42,.62,-8); couv(-1.0,.12,8); nouv(16,17,-2.2,2.42,10)
    camera((.32,-3.1,7.6),(.32,-.12,0),58,f=11,net=(0,.2,.05))
def avant():
    S(1200,1500); fond(SABLE); lumiere(**LUM)
    anc(6,7,.42,1.2,-7); pose(ferme(B(1),w=1.09,h=2.14,dos=B(28)),-.72,-1.02,0,rot=8,cx=.545,cy=1.07); anc(12,13,1.1,-1.42,-10)
    camera((.02,-3.0,7.4),(.02,.04,0),62,f=12,net=(0,0,.05))
def apres():
    S(1200,1500); fond(SABLE); lumiere(**LUM)
    nouv(6,7,.42,1.24,-7); couv(-.62,-1.06,8); nouv(16,17,1.92,-1.5,-10)
    camera((.02,-3.0,7.4),(.02,.04,0),62,f=12,net=(0,0,.05))
def macro():
    S(2000,1250); fond(EAU); lumiere(force=1.2,ciel=.32,angle=(-6.5,3.5,3.6))
    couv(0,0,-14); couv(1.98,.62,-14); couv(-1.98,-.62,-14)
    camera((.5,-2.75,2.45),(.08,.12,0),62,f=2.8,net=(.02,-.05,.05))
def _rang(L,y,W,g=.3):
    larg=[1.48 if (p=='couv' or len(p)==1) else 2.96 for p in L]; g=(W-sum(larg))/(len(L)-1) if len(L)>1 else 0; x=-W/2 if len(L)>1 else -larg[0]/2
    for p,l in zip(L,larg):
        if p=='couv': couv(x+l/2,y,0,leve=.02)
        elif len(p)==1: pose(ferme(A(p[0]),leve=.012),x+l/2,y,0,rot=0,cx=.74,cy=1.05)
        else: nouv(p[0],p[1],x+l/2,y,0)
        x+=l+g
PL=dict(force=1.5,ciel=.42,angle=(-8,7,10),taille=4)
def _plan(e):
    c=camera((0,0,20),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=e
def planche():
    S(2600,1337); fond(SABLE); lumiere(**PL)
    _rang(['couv',(24,),(2,3),(6,7)],1.2,9.78); _rang([(14,15),(16,17),(10,11)],-1.2,9.78); _plan(10.78)
def planchem():
    S(1100,2160); fond(SABLE); lumiere(**PL)
    for k,L in enumerate((['couv',(24,)],[(6,7)],[(16,17)])): _rang(L,2.32*(1-k),3.1)
    _plan(7.36)
def _film(): S(1280,800,16); fond(EAU); lumiere(**LUM); camera((0,-2.6,6.1),(0,.14,0),53)
SP=[(2,3),(6,7),(10,11),(14,15),(16,17),(20,21)]
def film(i,t):
    (g,d),(g2,d2)=SP[i],SP[(i+1)%len(SP)]; _film()
    o=ouverte(A(g),A(d2 if t>0 else d),leve_d=.05,leve_g=.035)
    if t>0: o+=tourne(A(d),A(g2),t,leve_d=.05,leve_g=.035)
    pose(o,0,0,0,rot=0,cy=1.05)
if quoi and quoi[0]=='film':
    F=22; n0=int(quoi[1]); pas=int(quoi[2])
    for k in range(n0,len(SP)*F,pas):
        f='f/%04d.png'%k
        if os.path.exists(f): continue
        film(k//F,(k%F)/F); bpy.context.scene.cycles.samples=16 if q>=.6 else 12; rend(f)
    sys.exit()
for n in quoi:
    globals()[n](); rend('r/%s.png'%n)
