import numpy as np,cv2,sys
def dev(p,seed=0,g=.0045):
    im=np.maximum(np.load(p)[...,2::-1],0).astype(np.float32);h,w=im.shape[:2];q=w/972
    s=cv2.resize(np.minimum(np.maximum(im-1.08,0),3),(w//4,h//4),interpolation=3);b=sum(cv2.resize(cv2.GaussianBlur(s,(0,0),k*q),(w,h))*a for k,a in ((3,.22),(12,.25),(40,.18)))
    im=im+b;x=np.where(im>.8,.8+.2*np.tanh((im-.8)/.45),im);o=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
    return (np.clip(o+np.random.default_rng(seed).normal(0,1,(h,w,1))*g,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    cv2.imwrite('/tmp/sy.png',np.hstack([cv2.resize(dev(f'/home/claude/w/acc/o/s_{k}.npy'),(486,759),interpolation=3) for k in('photo','culture','sites','outils')]))
