from quad import *
import glob,os
O='/home/claude/w/pr/'
plat('y_e25_mp_2.png',[(624,65),(770,62),(792,691),(643,695)],440,1880,O+'e25/mp1.png',r=5,rentre=1);plat('y_e25_mp_2.png',[(779,107),(922,99),(952,704),(808,711)],440,1880,O+'e25/mp2.png',r=5,rentre=1)
def blanc(f,box,cible=247):
    im=cv2.imread(f).astype(np.float32);x0,y0,x1,y1=box;w=np.percentile(im[y0:y1,x0:x1].reshape(-1,3),70,axis=0);v=np.clip(im*(cible/w),0,255);print(f,w);return v
v=blanc(O+'f26/affiche.png',(430,1250,620,1390));cv2.imwrite(O+'f26/affiche.png',v)
v=blanc(O+'f25/affiche.png',(430,1250,620,1390));cv2.imwrite(O+'f25/affiche.png',v)
# menu 2026 : partie cachée reprise de l'autre vue
a=cv2.imread(O+'f26/dedans.png').astype(np.float32);m=cv2.imread(O+'f26/dedans_m.png').astype(np.float32)
Q=np.float32([(206,100),(1079,160),(1050,597),(177,537)]);T=cv2.getPerspectiveTransform(Q,np.float32([[0,0],[1800,0],[1800,900],[0,900]]))
h=cv2.perspectiveTransform(np.float32([[(340,432),(1214,388),(1235,825),(361,869)]]),T)[0];mk=np.zeros((900,1800),np.uint8);cv2.fillPoly(mk,[np.int32(h)],255);mk=cv2.dilate(mk,np.ones((37,37)));print(h)
sift=cv2.SIFT_create(6000);g=lambda x:cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),6);R=np.zeros_like(a)
for x0,x1 in((0,900),(900,1800)):
    ma=(255-mk).copy();ma[:,:max(0,x0)]=0;ma[:,x1:]=0;mb=np.zeros_like(mk);mb[:,x0:x1]=255
    k1,d1=sift.detectAndCompute(g(a),ma);k2,d2=sift.detectAndCompute(g(m),mb);M=[p for p,q in cv2.BFMatcher().knnMatch(d2,d1,k=2) if p.distance<.78*q.distance]
    P=np.float32([k2[p.queryIdx].pt for p in M]);S=np.float32([k1[p.trainIdx].pt for p in M]);H,ok=cv2.findHomography(P,S,cv2.RANSAC,4);print(len(M),int(ok.sum()))
    w=cv2.warpPerspective(m,H,(1800,900),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);z=np.zeros((900,1800),bool);z[:,x0:x1]=1;v=z&(mk==0)
    for c in range(3):
        A=np.c_[cv2.GaussianBlur(w,(0,0),4)[v][::20,c],np.ones(v.sum())[::20]];s=np.linalg.lstsq(A,cv2.GaussianBlur(a,(0,0),4)[v][::20,c],rcond=None)[0];w[...,c]=w[...,c]*s[0]+s[1]
    R[z]=w[z]
f=cv2.GaussianBlur((mk>0).astype(np.float32),(0,0),5)[...,None];out=np.clip(a*(1-f)+R*f,0,255)
# papier ramené au blanc
wt=np.percentile(out[20:60,300:900].reshape(-1,3),60,axis=0);cv2.imwrite(O+'f26/menu.png',np.clip(out*(246/wt),0,255))
for s,n in(('e25',44),('e26',24)):
    for i in range(1,n+1): cv2.imwrite(O+f'{s}/a{i:02d}.jpg',cv2.imread(f'uw_{s}/p{i:02d}.png'),[1,96])
for s in('e26','e25','f25','f26'):
    for f_ in glob.glob(f'mur_{s}/*.png'):
        im=cv2.imread(f_);H,W=im.shape[:2]
        if 'aff' not in f_:   # coins arrondis : le fond du mur est remplacé par la couleur voisine
            r=int(W*(.088 if 'post' in f_ else .09))+3;mm=np.zeros((H,W),np.uint8);yy,xx=np.mgrid[0:H,0:W];dx=np.maximum(np.maximum(r-xx,xx-(W-1-r)),0);dy=np.maximum(np.maximum(r-yy,yy-(H-1-r)),0);mm[(dx*dx+dy*dy>(r-5)**2)&(dx>0)&(dy>0)]=255;im=cv2.inpaint(im,mm,5,cv2.INPAINT_TELEA)
        im=im[3:-3,3:-3];cv2.imwrite(O+f'{s}/'+os.path.basename(f_)[:-4]+'.jpg',im,[1,95])
