from psd_tools import PSDImage
import numpy as np, cv2
B='/mnt/user-data/uploads/CLIENTS/PIERCEVAL TATTOO/Cartes cadeaux/'
p=PSDImage.open(B+'mockup invit.psd')
def full(l):
    im=l.topil().convert('RGBA'); a=np.zeros((p.height,p.width,4),np.uint8); x,y=l.left,l.top
    im=np.array(im); x0,y0=max(x,0),max(y,0); s=im[y0-y:,x0-x:][:p.height-y0,:p.width-x0]; a[y0:y0+s.shape[0],x0:x0+s.shape[1]]=s; return a
for l in p.descendants():
    if l.kind in('pixel',): 
        a=full(l); n=l.name.lower(); cv2.imwrite(f'inv_{n}.png',cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA)); print(n,a.reshape(-1,4).min(0),a.reshape(-1,4).max(0),a.reshape(-1,4).mean(0))
    if l.kind=='smartobject':
        print(l.name,l.smart_object.transform_box if hasattr(l.smart_object,'transform_box') else '',l.smart_object.filetype, l.smart_object.filename)
    if l.kind in('curves','solidcolorfill'): print(l.name, getattr(l,'data',None))
