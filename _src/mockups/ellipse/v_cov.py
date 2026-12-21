import sys;sys.path.insert(0,'/tmp/e25');from lib import *
W,H=2800,1960
bg=fond(W,H,'#C9D9E4',lumiere=(.1,.0),force=.24,seed=13)
# marque-pages en éventail derrière la brochure
for k,(n,x,ang) in enumerate([('T_mp1.png',1630,-14),('T_mp2.png',1830,-4),('T_mp1.png',2030,7)]):
    m=scale(ld(n),300); m*=papier(m.shape[0],m.shape[1],(1,.94))[...,None]
    _,a=place(bg.copy(),m,x,430,ang=ang); bg=ombre(bg,a,40,36,30,fort=.30,contact=.3); bg,_=place(bg,m,x,430,ang=ang)
cv_=scale(ld('T_b1.png'),1000); cv_*=papier(cv_.shape[0],cv_.shape[1],(1.0,.92))[...,None]
_,a=place(bg.copy(),cv_,520,190,ang=-4); bg=ombre(bg,a,66,58,56,fort=.34,contact=.34); bg,_=place(bg,cv_,520,190,ang=-4)
y,x=np.mgrid[0:H,0:W];v=1-0.18*(((x-W*.4)/W)**2+((y-H*.35)/H)**2)*2
save(bg*v[...,None],'cover')
