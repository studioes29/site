"""coupe les objets au plus juste, cuit leurs trois ombres, écrit tout dans accueil/"""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/w/acc');from dev import dev;from devs import dev as devs
A='/home/claude/site/accueil/';O='/home/claude/w/acc/o/'
# nom : (source, exposition, largeur du fichier, largeur affichée, épaisseur : rayon proche et haut en px)
T={'tirage':('tirage',1.45,1080,330,4.5,15),'brochure':('brochure',1.5,640,190,6,17),'cartevisite':('carte',1.35,587,138,4,12),'tel':('tel',1.4,420,112,6.5,17),'ordi':('ordi',1.3,1100,216,8,24)}
def coupe(i,m=2):
    ys,xs=np.where(i[...,3]>8);return i[max(0,ys.min()-m):ys.max()+m+1,max(0,xs.min()-m):xs.max()+m+1]
def w(n,i,q=90): cv2.imwrite(A+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])
only=sys.argv[1:]
for n,(s,e,L,css,rs,rl) in T.items():
    if only and n not in only: continue
    j=coupe(dev(O+s+'.npy','/tmp/_.png',e));k=L/j.shape[1];j=cv2.resize(j,(L,round(j.shape[0]*k)),interpolation=3);w('j_'+n,j)
    h,W=j.shape[:2];cw,ch=round(W*1.6),round(h*1.6);c=np.zeros((ch,cw),np.float32);y,x=(ch-h)//2,(cw-W)//2;al=j[...,3].astype(np.float32)
    if n=='ordi':   # seul le socle touche la table ; l'écran, relevé, ne projette qu'une ombre diffuse derrière lui
        yb=int(h*.53);al2=al.copy();al2[:yb]*=np.linspace(.0,.55,yb)[:,None]**1.5;al=al2
    c[y:y+h,x:x+W]=al;px=W/css
    for p,r,q in(('c',1.1,2),('s',rs,2),('l',rl,4)):
        m=cv2.resize(c,(max(2,cw//(q)),max(2,ch//(q))),interpolation=3);m=cv2.GaussianBlur(m,(0,0),r*px/q,borderType=cv2.BORDER_CONSTANT);o=np.dstack([np.full(m.shape,22,np.float32)]*3+[m]);w(f'{p}_{n}',np.clip(o,0,255).astype(np.uint8),84)
    print(n,j.shape)
j=coupe(dev(O+'dos.npy','/tmp/_.png',1.35));r=cv2.imread(A+'j_cartevisite.webp',-1);w('j_cartevisitedos',cv2.resize(j,(r.shape[1],r.shape[0]),interpolation=3))
j=coupe(dev(O+'devis.npy','/tmp/_.png',1.55));w('j_devis',cv2.resize(j,(760,round(j.shape[0]*760/j.shape[1])),interpolation=3))
j=cv2.imread(A+'j_tirage.webp',-1);w('j_tirage-800',cv2.resize(j,(800,round(j.shape[0]*800/j.shape[1])),interpolation=3))
for k in('photo','culture','sites','outils'): w('sy_'+k,cv2.resize(devs(O+f's_{k}.npy'),(820,1281),interpolation=3),88)
