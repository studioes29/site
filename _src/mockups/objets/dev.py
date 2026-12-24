import numpy as np,cv2,sys
def dev(p,o,expo=1.,grain=.0035,noir=0.):
    a=np.load(p).astype(np.float32);A=np.clip(a[...,3:],0,1);x=a[...,:3]/np.maximum(A,1e-4)*expo;x=np.maximum(x-noir,0)/(1-noir);k=.80;x=np.where(x>k,k+(1-k)*(1-np.exp(-(x-k)/(1-k))),np.maximum(x,0));y=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
    y=y+np.random.default_rng(1).normal(0,grain,y.shape[:2]).astype(np.float32)[...,None];r=(np.clip(np.dstack([y[...,::-1],A]),0,1)*255+.5).astype(np.uint8);cv2.imwrite(o,r);return r
if __name__=='__main__': dev(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 1.)
