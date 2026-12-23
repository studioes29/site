
import cv2,numpy as np,sys
def tire(p,expo=1.,halo=.05,grain=.012,seed=1):
    x=np.load(p).astype(np.float32)*expo;h,w=x.shape[:2]
    s=min(h,w);b=sum(cv2.GaussianBlur(x,(0,0),s*k)*v for k,v in((.006,.5),(.025,.3),(.09,.2)));x=x*(1-halo)+b*halo   # voile de l'objectif autour des zones claires
    k=.78;x=np.where(x>k,k+(1-k)*(1-np.exp(-(x-k)/(1-k))),np.maximum(x,0));y=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
    g=np.random.default_rng(seed).normal(0,1,(h,w,1)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.6)[...,None]*1.7;y=y+g*grain*(.35+.65*(1-y.mean(-1,keepdims=True)))
    return (np.clip(y,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__': cv2.imwrite(sys.argv[2],tire(sys.argv[1],float(sys.argv[3]) if len(sys.argv)>3 else 1.))
