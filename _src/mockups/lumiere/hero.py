import sys;from scene import *
a=lambda n:PAGES+f'a{n:02d}.jpg'
def lum(px,py,k,vers=(1470,1000)):
    """agrandit la lumière 1/k fois ; le point (px,py) de l'image reçoit la lumière du point `vers` de la photo"""
    c=Q.i2w([[px,py]])[0];d=Q.i2w([vers])[0];return [k,0,d[0]-k*c[0],0,k,d[1]-k*c[1]]
def paire(p1,p2,r1,r2):
    S=Scene();ferme_dos(S,*pose_dos(*p2,r2),r2,a(24),a(23),lift=.14);ferme(S,*pose(*p1,r1),r1,a(1),a(2),a(24),a(23),z0=.47,lift=.55);return S
# format : taille, échelle, coin du cadre dans la photo, brochures (avant, arrière), lumière
F={'cover':(2600,1400,4350/2600,-1020,-112,(1870,1000),(2270,1090),-48,-65,(1860,960,.68,(1530,930))),
   'cover-m':(1700,1500,3080/1700,125,-360,(1790,960),(2190,1060),-48,-66,(1800,930,.74,(1500,930))),
   'cover-43':(1600,1300,2340/1600,770,60,(1740,1000),(2140,1100),-48,-66,(1930,1040,.84,(1520,960))),
   'carte':(1200,1500,2060/1200,900,-330,(1740,930),(2130,1040),-48,-67,(1930,960,.74,(1520,960)))}
if __name__=='__main__':
    q='q' in sys.argv;out=[]
    for n,(W,H,e,x,y,p1,p2,r1,r2,l) in F.items():
        if len(sys.argv)>1 and sys.argv[1]!='q' and n not in sys.argv[1:]: continue
        k=3 if q else 1;r=paire(p1,p2,r1,r2).rendu(W//k,H//k,cam_photo(x,y,e*k),lum(*l),lin('#C3D9D3'),spp=9 if q else 25,nl=2,na=2,rl=3 if q else 6,ks=.36,gmode=1,gs=62)
        im=sortie(r,expo=1.02,grain=.009);cv2.imwrite(f's/{n}.png',im);out.append(im)
    h=500;cv2.imwrite('hero.png',np.hstack([cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA) for i in out]))
