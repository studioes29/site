import numpy as np,cv2
from tirage import tire
from PIL import Image
I='/home/claude/site/projets/la-soute/img/site-'
for f in('cover','cover-m','cover-43'):
    x=np.load(f's_sou/{f}.npy').astype(np.float32);w=x.shape[1];t=np.clip(np.arange(w)/w/.5,0,1);t=t*t*(3-2*t);g=(.52+.48*t)[None,:,None];np.save('_x.npy',x*g);im=tire('_x.npy');cv2.imwrite(f's_sou/{f}.png',im);Image.fromarray(im[...,::-1]).save(I+f+'.webp',quality=91,method=6)
