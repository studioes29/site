import cv2,numpy as np,subprocess,math
D='/home/claude/site/projets/';W='/home/claude/w/sw/'
def al(a,enc,fond,lo=.12,hi=.88,p=6):
    a=a.astype(np.float32);e=np.float32([int(enc[i:i+2],16) for i in(5,3,1)]);f=np.float32([int(fond[i:i+2],16) for i in(5,3,1)]);v=e-f;t=((a-f)@v)/(v@v);t=np.clip((t-lo)/(hi-lo),0,1);ys,xs=np.where(t>.5);t=t[max(0,ys.min()-p):ys.max()+p,max(0,xs.min()-p):xs.max()+p]
    o=np.zeros(t.shape+(4,),np.uint8);o[...,:3]=e;o[...,3]=t*255;return o
w=lambda im,s,n,q=101:(cv2.imwrite(D+f'{s}/img/{n}.webp',im,[64,q]),print(s,n,im.shape))
S='la-soute'
w(cv2.resize(cv2.imread(W+'logo.png',-1),None,fx=.8,fy=.8,interpolation=3),S,'logo')
g=cv2.imread(W+'guideA.jpg');z=g[925:1215,130:640];f='#%02X%02X%02X'%tuple(int(v) for v in np.median(z[:20].reshape(-1,3),0)[::-1]);print(f);w(al(z,'#141210',f),S,'titre')
y=cv2.imread(W+'sym.jpg');w(cv2.resize(y[60:1940,60:1940],(900,900),interpolation=3),S,'hublot',92)
exec(open(W+'post.py').read().split('with P()')[0].split('L=[')[0].replace("T=open('post.html').read()",'').replace('from playwright.sync_api import sync_playwright as P',''))
sv=lambda s,n,c,w_,h,x='':open(D+f'{s}/img/{n}.svg','w').write(f'<svg {x}xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w_} {h}" width="{w_}" height="{h}">{c}</svg>')
sv(S,'eclats',''.join(f'<g transform="translate({x} {y})">{c}</g>' for x,y,c in((0,0,SO('#FFE45C')),(240,0,FL('#F8C6D2')),(0,230,ET('#FF6A54')),(240,230,E5('#4A52E0')))),440,430)
sv(S,'couleurs',''.join(f'<rect x="{i*100}" width="101" height="400" fill="{c}"/>' for i,c in enumerate(['#13153E','#FFE45C','#FF6A54','#CAC2F3','#F8C6D2','#FFD3AE','#BFDAF7','#C8EBD7'])),800,400,'preserveAspectRatio="none" ')
from PIL import Image
C='/mnt/user-data/uploads/CLIENTS/'
def deux(im,s,n,W_=2000):
    im=im.convert('RGB');im=im.resize((W_,round(im.height*W_/im.width)),3) if im.width>W_ else im;im.save(D+f'{s}/img/{n}.webp',quality=90,method=6);im.resize((900,round(900*im.height/im.width)),3).save(D+f'{s}/img/{n}-900.webp',quality=86,method=6);print(s,n,im.size)
P_=C+'LA SOUTE/Site internet/';deux(Image.open(P_+'m_concert.jpg').crop((0,600,1170,2062)),S,'tel-concert');q_=Image.new('RGB',(1304,1630),(255,243,227));q_.paste(Image.open(P_+'m_drawer.jpg').convert('RGB').crop((0,768,1170,2144)),(67,0));deux(q_,S,'tel-reserver')
S='atrium';subprocess.run(['pdftoppm','-r','600','-f','8','-l','8','-png',C+'ATRIUM/cc.pdf','/tmp/at8'],stderr=-3);subprocess.run(['pdftoppm','-r','600','-f','3','-l','3','-png',C+'ATRIUM/cc.pdf','/tmp/at3'],stderr=-3);subprocess.run(['pdftoppm','-r','900','-f','14','-l','14','-png',C+'ATRIUM/cc.pdf','/tmp/at14'],stderr=-3)
a=cv2.imread('/tmp/at8-08.png');h,W_=a.shape[:2];print(a.shape);cv2.imwrite('/tmp/at8.jpg',cv2.resize(a[int(.44*h):int(.7*h)],None,fx=.4,fy=.4))
b=cv2.imread('/tmp/at3-03.png');h,W_=b.shape[:2];cv2.imwrite('/tmp/at3.jpg',cv2.resize(b[int(.2*h):int(.33*h),int(.12*W_):int(.75*W_)],None,fx=.4,fy=.4))
c=cv2.imread('/tmp/at14-14.png');h,W_=c.shape[:2];cv2.imwrite('/tmp/at14.jpg',cv2.resize(c[int(.35*h):int(.65*h),int(.3*W_):int(.7*W_)],None,fx=.3,fy=.3))
def trans(z):
    z=z.astype(np.float32)/255;a_=1-z.min(2);c_=np.where(a_[...,None]>1e-3,(z-(1-a_[...,None]))/np.maximum(a_[...,None],1e-3),0);o=np.dstack([np.clip(c_,0,1)*255,a_*255]).astype(np.uint8);ys,xs=np.where(a_>.3);return o[max(0,ys.min()-8):ys.max()+9,max(0,xs.min()-8):xs.max()+9]
h,W_=a.shape[:2];t=trans(a[int(.448*h):int(.625*h),int(.1*W_):int(.9*W_)]);w(cv2.resize(t,None,fx=1300/t.shape[1],fy=1300/t.shape[1],interpolation=3),S,'titre')
h,W_=b.shape[:2];navy='#%02X%02X%02X'%tuple(int(v) for v in np.median(b[:200].reshape(-1,3),0)[::-1]);print('navy',navy);z=b[int(.165*h):int(.165*h)+1390,int(.125*W_)-60:int(.125*W_)+1440].copy();z[620:]=np.median(b[:200].reshape(-1,3),0);z=np.vstack([z[-140:],z[:-140]]);w(cv2.resize(z,(900,round(900*z.shape[0]/z.shape[1])),interpolation=3),S,'edito',92)
h,W_=c.shape[:2];s_=al(c[int(.385*h):int(.49*h),int(.4*W_):int(.6*W_)],'#FFFFFF',navy);w(cv2.resize(s_,None,fx=.6,fy=.6,interpolation=3),S,'symbole')
p=Image.open(C+'ATRIUM/links/anime-night-sky-illustration.jpg').convert('RGB');p.crop((2700,960,5900,3920)).resize((900,832),3).save(D+'atrium/img/ciel.webp',quality=90,method=6)
def r(im,x,cx=.5,cy=.5):
    W1,H1=im.size
    if W1/H1>x: k=round(H1*x);q=round((W1-k)*cx);return im.crop((q,0,q+k,H1))
    k=round(W1/x);q=round((H1-k)*cy);return im.crop((0,q,W1,q+k))
deux(r(Image.open(C+'ATRIUM/Free_Banner_Mockup_e copie.jpg').crop((700,350,5100,3350)),1.6,cy=.45),S,'couverture');deux(r(Image.open(C+'ATRIUM/Free_Banner_Mockup_1 copie.jpg'),1.6,cy=.6),S,'bache-g')
