"""Redresse chaque support d'un mur défilant (géométrie de mur_tpl.html), moyenne toutes ses vues, supprime les doublons."""
import cv2,numpy as np,os,sys,math
ex=lambda x:0 if x<=0 else 1 if x>=1 else 1-2**(-10*x)
O=lambda n:[((k*37)%100)/100 for k in range(n)]
P=dict(w=250,ratio=1.25,gap=22,v=70,n=7,dir='col',zoom=(1.1,1.0));S=dict(w=205,ratio=1.778,gap=22,v=90,n=8,dir='col',zoom=(1.1,1.0));A=dict(w=250,ratio=1.414,gap=22,v=80,n=5,dir='row',zoom=(1.1,1.0))
CF={'e26':(3.2,[dict(P,ang=-8,t='post',ratio=1.333),dict(S,ang=7,t='story'),dict(A,ang=-6,t='aff')]),
    'f25':(3.2,[dict(P,ang=-8,t='post'),dict(S,ang=7,t='story')]),
    'f26':(3.2,[dict(P,ang=-8,t='post',ratio=1.333),dict(S,ang=7,t='story')]),
    'e25':([3.2,3.0,3.2,3.4],[dict(P,ang=-9,t='post',zoom=(1.12,1.0),off=[0,.5,.15,.7,.3,.85,.05]),dict(S,ang=7,ratio=16/9,gap=20,t='story',zoom=(1.0,1.1),off=[.3,0,.6,.2,.8,.4,.1,.7]),dict(A,ang=-6,t='aff',off=[0,.45,.2,.7,.35])])}
def go(f):
    ds,sc=CF[f];cap=cv2.VideoCapture(f+'_de.mp4');nf=int(cap.get(7));t0=0;os.makedirs('mur_'+f,exist_ok=True)
    for k,s in enumerate(sc):
        d=ds if isinstance(ds,float) else ds[k];w,h=s['w'],s['w']*s['ratio'];lw=(w if s['dir']=='col' else h)+s['gap'];st=(h if s['dir']=='col' else w)+s['gap'];L=16*st;off=s.get('off',O(s['n']));tot=s['n']*lw-s['gap'];TW=760;TH=round(TW*s['ratio']);acc={}
        for i in range(math.ceil((t0+d*.02)*30),int((t0+d)*30)-1,4):
            cap.set(1,i);ok,im=cap.read()
            if not ok: continue
            im=im.astype(np.float32);t=i/30;u=(t-t0)/d;kick=(1-ex(u*3.2))*420;z=s['zoom'][0]+(s['zoom'][1]-s['zoom'][0])*u;a=math.radians(s['ang']);c,sn=math.cos(a)*z,math.sin(a)*z
            B=np.float64([[c,-sn,640],[sn,c,400],[0,0,1]])@np.float64([[1,0,-tot/2 if s['dir']=='col' else -1800],[0,1,-1400 if s['dir']=='col' else -tot/2],[0,0,1]])
            for l in range(s['n']):
                sg=1 if l%2 else -1;m=((sg*(s['v']*(t-t0)+kick)+off[l]*600)%(L/2))
                for j in range(16):
                    x,y=(l*lw,-m+300+j*st) if s['dir']=='col' else (-m+300+j*st,l*lw)
                    M=np.diag([2,2,1.])@B@np.float64([[w/TW,0,x],[0,h/TH,y],[0,0,1]]);q=(M@np.float64([[0,TW,TW,0],[0,0,TH,TH],[1,1,1,1]]))[:2]
                    if q[0].max()<0 or q[0].min()>2560 or q[1].max()<0 or q[1].min()>1600: continue
                    v=cv2.warpAffine(im,M[:2],(TW,TH),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP);mk=cv2.warpAffine(np.ones(im.shape[:2],np.float32),M[:2],(TW,TH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);mk=(mk>.99).astype(np.float32)
                    if mk.sum()<TW*TH*.12: continue
                    A_=acc.setdefault((l,j%8),[np.zeros((TH,TW,3),np.float32),np.zeros((TH,TW),np.float32)]);A_[0]+=v*mk[...,None];A_[1]+=mk
        R=[];
        for key,(a_,w_) in acc.items():
            cov=(w_>0).mean()
            if cov<.985: continue
            im2=np.clip(a_/np.maximum(w_,1)[...,None],0,255).astype(np.uint8);th=cv2.GaussianBlur(cv2.resize(im2,(48,60),interpolation=3),(0,0),1).astype(np.float32);R.append((cov,w_.mean(),im2,th))
        R.sort(key=lambda r:(-round(r[0],3),-r[1]));K=[]
        for r in R:
            if all(np.abs(r[3]-q[3]).mean()>9 for q in K): K.append(r)
        for n,r in enumerate(K):
            im2=cv2.addWeighted(r[2],1.5,cv2.GaussianBlur(r[2],(0,0),1.4),-.5,0);cv2.imwrite(f'mur_{f}/{s["t"]}{n:02d}.png',im2)
        print(f,s['t'],len(acc),'->',len(K),[round(r[0],2) for r in K]);t0+=d
for f in sys.argv[1:]: go(f)
