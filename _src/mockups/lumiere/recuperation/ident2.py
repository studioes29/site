import cv2,numpy as np
P='/home/claude/w/pr/';D='/home/claude/site/projets/'
SL={'e26':'ellipse-saison-septembre-decembre-2026','e25':'ellipse-saison-2025-2026','f26':'festin-d-mouettes-2026','f25':'festin-d-mouettes-2025'}
def al(f,box,k=3,canal=None,inv=False,s=.5,r=.42):
    a=cv2.imread(P+f).astype(np.float32);h,w=a.shape[:2];x0,y0,x1,y1=[int(v) for v in(box[0]*w,box[1]*h,box[2]*w,box[3]*h)];a=a[y0:y1,x0:x1]
    g=a.mean(2) if canal is None else a@np.float32(canal);g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);g=cv2.GaussianBlur(g,(0,0),.55*k)
    lo,hi=np.percentile(g,(1,98));g=(g-lo)/(hi-lo);g=g if inv else 1-g;return np.clip((g-(1-s if not inv else s))/r+.5,0,1)
def bb(m,p=3): y,x=np.where(m>.5);return max(0,x.min()-p),max(0,y.min()-p),x.max()+p,y.max()+p
H=lambda c:np.float32([int(c[i:i+2],16) for i in(5,3,1)])
def ecrit(sl,nom,a,c,fond=None,boite=None):
    x0,y0,x1,y1=boite or bb(a);A=a[y0:y1,x0:x1,None];o=np.zeros(A.shape[:2]+(4,),np.float32);o[...,:3]=H(c);o[...,3:]=A*255
    if fond is not None:
        F,fc=fond;F=F[y0:y1,x0:x1,None];t=A+F*(1-A);o[...,:3]=(H(c)*A+H(fc)*F*(1-A))/np.maximum(t,1e-6);o[...,3:]=t*255
    cv2.imwrite(D+SL[sl]+f'/img/{nom}.webp',o.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,101]);print(sl,nom,o.shape[1::-1])
f='e26/aff02.jpg';a=al(f,(.05,.575,.75,.672));n=al(f,(.05,.636,.75,.672));y=a.shape[0]-n.shape[0];n=al(f,(.05,.636,.75,.672),s=.6);a[y:]=n[:a.shape[0]-y];x0,y0,x1,y1=bb(n);F=np.zeros_like(a);F[y+(y0+y1)//2:,x0+45:x1+18]=1;X=bb(a);ecrit('e26','titre',a,'#141414',(F,'#E2EDF6'),(X[0],X[1],X[2],a.shape[0]))
ecrit('e26','date',al(f,(.05,.69,.7,.7625),s=.58),'#141414')
ecrit('e25','titre',al('e25/aff01.jpg',(.03,.06,.6,.17),inv=True),'#FFFFFF')
ecrit('e25','ellipse',al('e25/a01.jpg',(.24,.08,.77,.30),canal=(0,.2,.8),inv=True,s=.7,r=.5),'#FFFFFF')
ecrit('e25','date',al('e25/aff03.jpg',(.05,.81,.5,.885)),'#141414')
ecrit('f26','logo',al('f26/menu.png',(.82,.215,.945,.42)),'#1D1D1B');ecrit('f26','mot',al('f26/menu.png',(.03,.11,.236,.24)),'#1D1D1B')
r=(.3,.7,0)
ecrit('f25','logo',al('f25/dedans.png',(.81,.225,.945,.42),canal=r),'#A9293A');ecrit('f25','mot',al('f25/dedans.png',(.015,.19,.222,.31),canal=r),'#A9293A');ecrit('f25','plat',al('f25/dedans.png',(.262,.128,.472,.182),canal=r),'#A9293A')
C=['#05A252','#DF7C30','#C92220','#D5B942','#7BA360','#E2EDF6','#F5E1F5','#F7EEE1'];w,hh,g=150,58,11
S=lambda s,n,c,w,h:open(D+SL[s]+f'/img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{c}</svg>')
S('e26','pastilles',''.join(f'<rect y="{i*(hh+g)}" width="{w}" height="{hh}" rx="9" fill="{c}"/>' for i,c in enumerate(C)),w,8*(hh+g)-g)
S('f26','couleurs',''.join(f'<rect x="{i*100}" width="101" height="400" fill="{c}"/>' for i,c in enumerate(['#FFE30C','#F732A1','#4BC83F','#7387D3','#FFA52B'])),500,400)
# détails pleine fenêtre (cadrés, non déformés)
def crop(f,s,n,b,W=900):
    a=cv2.imread(P+f);h,w=a.shape[:2];z=a[int(b[1]*h):int(b[3]*h),int(b[0]*w):int(b[2]*w)];print(s,n,z.shape,z.shape[1]/z.shape[0]);cv2.imwrite(D+SL[s]+f'/img/{n}.webp',z,[64,92])
crop('f26/story03.jpg','f26','cadre',(.02,.02,.98,.62))
a=cv2.imread(P+'e26/a16.jpg');print(a.shape);cv2.imwrite('q16.jpg',cv2.resize(a,None,fx=.6,fy=.6))
A,B=[cv2.resize(cv2.imread(P+f'e25/{x}.png'),(170,726),interpolation=cv2.INTER_AREA) for x in('mp1','mp2')];o=np.zeros((726,170*2+38,4),np.uint8);o[:,:170,:3]=A;o[:,208:,:3]=B;o[:,:170,3]=o[:,208:,3]=255;cv2.imwrite(D+SL['e25']+'/img/marque.webp',o,[64,101])
z=cv2.imread(P+'f25/post05.jpg');cv2.imwrite(D+SL['f25']+'/img/etiquette.webp',z[4:-4,4:-4],[64,92])
z=a[20:640,60:900].copy();hh=z.shape[0];o=np.full((778,840,3),253,np.uint8);t=a[640:660,1020:1040].reshape(-1,3).mean(0);o[:]=t
z=z[:hh];o[:hh]=z
# sous la vague : papier nu (le titre est retiré du détail)
m=a[600:640,60:900];k=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY);o[620-6:]=t;cv2.imwrite(D+SL['e26']+'/img/vague.webp',o,[64,92]);cv2.imwrite('q16.jpg',o)

f=D+SL['f26']+'/img/couleurs.svg';t=open(f).read().replace('<svg ','<svg preserveAspectRatio="none" ',1);open(f,'w').write(t)
