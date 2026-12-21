import sys,shutil
sys.path.insert(0,'/tmp/e25')
import lib
from lib import *
from PIL import Image
A,src,out,bgc=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
lib.F=A+'/'
W,H=2800,1960
bg=fond(W,H,bgc,lumiere=(.1,.0),force=.24,seed=31)
im=Image.open(A+'/'+src); r=im.height/im.width
w=2100 if r<1 else 1150
m=scale(ld(src),w); m=m*papier(m.shape[0],m.shape[1],(1.0,.93))[...,None]
x0=(W-m.shape[1])//2; y0=(H-m.shape[0])//2-20
_,a=place(bg.copy(),m,x0,y0,ang=-3); bg=ombre(bg,a,60,54,50,fort=.32,contact=.3); bg,_=place(bg,m,x0,y0,ang=-3)
save(bg,'_p'); i=Image.open('/tmp/e25/o/_p.png').convert('RGB')
i.save(out+'.webp',quality=86); i.resize((800,560),Image.LANCZOS).save(out+'-800.webp',quality=84)
