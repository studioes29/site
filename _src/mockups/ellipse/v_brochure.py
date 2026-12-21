import sys;sys.path.insert(0,'/tmp/e25');from lib import *
W,H=2800,1960
def spread(l,r,pw):
    L=scale(ld(l),pw);R=scale(ld(r),pw);h=L.shape[0]
    x=np.linspace(0,1,pw)
    gl=1-0.30*np.exp(-((1-x)/0.035)**2)-0.07*np.exp(-((1-x)/0.2)**2)+0.03*np.exp(-((x-.35)/.3)**2)
    gr=1-0.22*np.exp(-((x)/0.03)**2)-0.05*np.exp(-((x)/0.16)**2)+0.025*np.exp(-((x-.6)/.3)**2)
    S=np.hstack([L*gl[None,:,None],R*gr[None,:,None]])
    return S*papier(h,2*pw,(0.98,1.0))[...,None]
def compo(name,l,r,c='#C9D9E4',cov=True):
    bg=fond(W,H,c,lumiere=(.1,.0),force=.24,seed=11)
    if cov:
        cv_=scale(ld('T_b1.png'),860); cv_*=papier(cv_.shape[0],cv_.shape[1],(1.0,.92))[...,None]
        _,a=place(bg.copy(),cv_,260,330,ang=6)
        bg=ombre(bg,a,60,54,50,fort=.30,contact=.32); bg,_=place(bg,cv_,260,330,ang=6)
        x0,y0,pw=1020,420,700
    else: x0,y0,pw=370,330,1000
    b=spread(l,r,pw)
    _,a=place(bg.copy(),b,x0,y0,ang=-2.5)
    bg=ombre(bg,a,64,58,56,fort=.34,contact=.32); bg,_=place(bg,b,x0,y0,ang=-2.5)
    y,x=np.mgrid[0:H,0:W];v=1-0.18*(((x-W*.4)/W)**2+((y-H*.35)/H)**2)*2
    save(bg*v[...,None],name)
compo('brochure','T_b4.png','T_b5.png')
compo('brochure2','T_b28.png','T_b29.png',c='#C9D9E4',cov=False)
