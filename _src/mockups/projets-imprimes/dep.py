import sys
sys.path.insert(0,'/tmp/e25')
import lib
from lib import *
from PIL import Image
A,out,bgc=sys.argv[1],sys.argv[2],sys.argv[3]
lib.F=A+'/'
W,H=2800,1960
bg=fond(W,H,bgc,lumiere=(.1,.0),force=.24,seed=41)
for k,(f,x,y,ang) in enumerate([('aut01.jpg',380,260,-4),('aut00.jpg',700,820,3)]):
    m=scale(ld(f),1750); m=m*papier(m.shape[0],m.shape[1],(1.0,.93))[...,None]
    _,a=place(bg.copy(),m,x,y,ang=ang); bg=ombre(bg,a,50,44,44,fort=.32,contact=.3); bg,_=place(bg,m,x,y,ang=ang)
save(bg,'_d'); i=Image.open('/tmp/e25/o/_d.png').convert('RGB')
i.save(out+'.webp',quality=86); i.resize((800,560),Image.LANCZOS).save(out+'-800.webp',quality=84)
