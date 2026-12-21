import numpy as np, cv2
from PIL import Image
F='/tmp/e25/f/'
def ld(n):
    a=np.array(Image.open(F+n).convert('RGB')).astype(np.float32)/255
    return a
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
def fond(W,H,c='#E6DED0',lumiere=(0.0,0.0),force=.16,grain=.018,seed=1):
    rng=np.random.default_rng(seed)
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    lx,ly=lumiere; d=np.sqrt(((x/W-lx))**2+((y/H-ly)*0.8)**2)
    g=1+force*(0.55-d)
    n=rng.normal(0,1,(H//4,W//4)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.2),(W,H))
    f=rng.normal(0,1,(H,W)).astype(np.float32)
    lo=cv2.resize(rng.normal(0,1,(8,12)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    t=g+grain*n*1.4+grain*0.6*f+0.012*lo
    return np.clip(hexc(c)[None,None,:]*t[...,None],0,1)
def ombre(bg,mask,dx,dy,flou,fort=.38,contact=.22,cflou=None):
    H,W=bg.shape[:2]
    M=np.float32([[1,0,dx],[0,1,dy]])
    s=cv2.warpAffine(mask,M,(W,H)); s=cv2.GaussianBlur(s,(0,0),flou)
    c=cv2.GaussianBlur(mask,(0,0),cflou or max(2,flou/10))
    k=1-np.clip(fort*s+contact*c,0,.92)
    return bg*k[...,None]
def place(bg,img,x,y,shade=None,ang=0):
    h,w=img.shape[:2]
    rgba=np.dstack([img,np.ones((h,w),np.float32)])
    if shade is not None: rgba[...,:3]*=shade[...,None]
    c=(w/2,h/2); M=cv2.getRotationMatrix2D(c,ang,1); M[0,2]+=x; M[1,2]+=y
    H,W=bg.shape[:2]
    o=cv2.warpAffine(rgba,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    a=o[...,3:4]; return bg*(1-a)+o[...,:3]*a, o[...,3]
def papier(h,w,lum=(1.0,.94),dir='x',seed=3):
    rng=np.random.default_rng(seed)
    if dir=='x': g=np.linspace(lum[0],lum[1],w)[None,:]*np.ones((h,1))
    else: g=np.linspace(lum[0],lum[1],h)[:,None]*np.ones((1,w))
    n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.7)*.012
    return (g+n).astype(np.float32)
def save(img,name,w=1400):
    img=np.clip(img,0,1); h=int(img.shape[0]*w/img.shape[1])
    Image.fromarray((cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)).save('/tmp/e25/o/%s.png'%name)
def scale(img,w): h=int(img.shape[0]*w/img.shape[1]); return cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA)
