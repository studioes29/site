import hf,sys,cv2,numpy as np
q=int(sys.argv[1]);o=[]
for n in sys.argv[2:]:
    im=hf.rend(n,['carte'],q)[0];h,w=im.shape[:2]
    if q>1: im=im.copy();cv2.rectangle(im,(0,int(.72*h)),(int(.82*w),h),(20,20,20),-1)
    o.append(cv2.resize(im,(450,720)))
cv2.imwrite('ca.png',np.hstack(o))
