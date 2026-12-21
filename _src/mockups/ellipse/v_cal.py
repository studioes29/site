import sys;sys.path.insert(0,'/tmp/e25');from lib import *
W,H=2800,1960
bg=fond(W,H,'#E4DDD1',lumiere=(.1,.0),force=.24,seed=17)
for n,x,y,ang,w in [('cal-2.png',1330,560,5,1160),('cal-1.png',300,240,-3,1160)]:
    m=scale(ld(n),w); m*=papier(m.shape[0],m.shape[1],(1,.95))[...,None]
    _,a=place(bg.copy(),m,x,y,ang=ang); bg=ombre(bg,a,56,50,46,fort=.32,contact=.32); bg,_=place(bg,m,x,y,ang=ang)
save(bg,'calendrier')
