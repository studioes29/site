"""coupe les objets au plus juste, cuit leurs trois ombres, écrit tout dans accueil/"""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/w/acc');from dev import dev;from devs import dev as devs
A='/home/claude/site/accueil/';O='/home/claude/w/acc/o/'
# nom : (source, exposition, largeur du fichier, largeur affichée, épaisseur : rayon proche et haut en px)
T={'tirage':('tir_danakil',1.45,1000,316,4.5,15),'brochure':('brochure',1.5,640,190,6,17),'cartevisite':('cv',1,440,94,4,12),'tel':('tel',1.4,420,112,6.5,17),'ordi':('ordi',1.3,1100,216,8,24)}
def coupe(i,m=2):
    ys,xs=np.where(i[...,3]>8);return i[max(0,ys.min()-m):ys.max()+m+1,max(0,xs.min()-m):xs.max()+m+1]
def w(n,i,q=90): cv2.imwrite(A+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])
def visite():
    """recto de la carte : dorure rendue à plat, coins arrondis, tranche lavande en bas et à droite"""
    i=devs(O+'cv_G.npy');h,w_=i.shape[:2];r=int(w_*.24/5.4);e=7;M=np.zeros((h+e+4,w_+e+4),np.uint8)
    def rr(dx,dy):
        m=np.zeros_like(M);a,b=dx+2,dy+2;cv2.rectangle(m,(a+r,b),(a+w_-r,b+h-1),255,-1);cv2.rectangle(m,(a,b+r),(a+w_-1,b+h-r),255,-1)
        for x in(a+r,a+w_-1-r):
            for y in(b+r,b+h-1-r): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
        return m
    f=rr(0,0);t=np.maximum.reduce([rr(k//2,k) for k in range(e)]);c=np.full((*M.shape,3),(214,142,160),np.uint8);p=np.zeros_like(c);p[2:2+h,2:2+w_]=i;A=f[...,None]/255.;return np.dstack([(c*(1-A)+p*A).astype(np.uint8),t])
only=sys.argv[1:]
for n,(s,e,L,css,rs,rl) in T.items():
    if only and n not in only: continue
    j=visite() if n=='cartevisite' else coupe(dev(O+s+'.npy','/tmp/_.png',e,noir=.026 if n=='tirage' else 0.));k=L/j.shape[1];j=cv2.resize(j,(L,round(j.shape[0]*k)),interpolation=3);w('j_'+n,j)
    h,W=j.shape[:2];cw,ch=round(W*1.6),round(h*1.6);c=np.zeros((ch,cw),np.float32);y,x=(ch-h)//2,(cw-W)//2;al=j[...,3].astype(np.float32)
    if n=='ordi':   # seul le socle touche la table ; l'écran, relevé, ne projette qu'une ombre diffuse derrière lui
        yb=int(h*.53);al2=al.copy();al2[:yb]*=np.linspace(.0,.55,yb)[:,None]**1.5;al=al2
    c[y:y+h,x:x+W]=al;px=W/css
    for p,r,q in(('c',1.1,2),('s',rs,2),('l',rl,4)):
        m=cv2.resize(c,(max(2,cw//(q)),max(2,ch//(q))),interpolation=3);m=cv2.GaussianBlur(m,(0,0),r*px/q,borderType=cv2.BORDER_CONSTANT);o=np.dstack([np.full(m.shape,22,np.float32)]*3+[m]);w(f'{p}_{n}',np.clip(o,0,255).astype(np.uint8),84)
    print(n,j.shape)
j=coupe(dev(O+'dos.npy','/tmp/_.png',1.68));r=cv2.imread(A+'j_cartevisite.webp',-1);w('j_cartevisitedos',cv2.resize(j,(r.shape[1],r.shape[0]),interpolation=3))
for n,k in(('philippe','tirage2'),('matmatah','tirage3')): j=coupe(dev(O+f'tir_{n}.npy','/tmp/_.png',1.45,noir=.026));r=cv2.imread(A+'j_tirage.webp',-1);w('j_'+k,cv2.resize(j,(r.shape[1],r.shape[0]),interpolation=3))
j=coupe(dev(O+'devis.npy','/tmp/_.png',1.55));w('j_devis',cv2.resize(j,(760,round(j.shape[0]*760/j.shape[1])),interpolation=3))
for k in('photo','culture','sites','outils'): w('sy_'+k,cv2.resize(devs(O+f's_{k}.npy'),(820,1281),interpolation=3),88)
