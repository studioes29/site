import sys;sys.path.insert(0,'/tmp/e25');from lib import *
W,H=2800,1960
bg=fond(W,H,'#E4DDD1',lumiere=(-.1,.3),force=.30,grain=.022,seed=21)
names=['acqua','portes','avant','pyjama','bulle','piano']
pw=560; gap=70; x0=(W-(3*pw+2*gap))//2; ph=int(pw*1.415); y0=(H-(2*ph+gap))//2
for k,n in enumerate(names):
    im=scale(ld('T_%s.png'%n),pw); im=im[:ph] if im.shape[0]>ph else im
    im=im*papier(im.shape[0],im.shape[1],(1.0,.95))[...,None]
    x=x0+(k%3)*(pw+gap); y=y0+(k//3)*(ph+gap)
    _,a=place(bg.copy(),im,x,y)
    bg=ombre(bg,a,30,16,18,fort=.32,contact=.25,cflou=2); bg,_=place(bg,im,x,y)
save(bg,'affiches')
