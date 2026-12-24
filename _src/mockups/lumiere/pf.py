import sys;from hf import *
A=lambda n,i:P+f'{n}/a{i:02d}.jpg'
HA={'e26':20.97,'e25':21.14,'sou':20.97,'atr':21.0,'pps':20.99};NP={'e26':24,'e25':44,'sou':32,'atr':24,'pps':32}
def cadre(S,larg,cx,cy,k,vers,W,H,tab,q,incl=5,ks=None):
    ks=ks if ks is not None else next((KS[n] for n in KS if PR[n][1]==tab),.3)
    d=np.float64(Q.i2w([vers])[0]);la=[k,0,d[0]-k*cx,0,k,d[1]-k*cy]
    r=S.rendu(W//q,H//q,cam_dessus(cx,cy,larg,W//q,H//q,incl=incl,dist=larg*3.2),la,lin(tab),spp=9 if q>1 else 25,nl=3,na=3,rl=3 if q>1 else 6,gmode=1,gs=W/q/larg*1.4,ks=ks)
    return sortie(r,expo=1.0,grain=.007)
def B(S,n,x,y,i,h):
    H_=HA[n];N=NP[n];T=.34 if N<30 else .42 if N<40 else .52;k=dict(H_=H_,T=T,h=h,lift=.30)
    if i==1: ferme(S,x,y,0,A(n,1),A(n,2),A(n,N),A(n,N-1),**k)
    elif i==N: ferme_dos(S,x+14.8,y,0,A(n,N),A(n,N-1),**k)
    else: ouvert(S,x+14.8,y,0,A(n,i),A(n,i+1),TG=.05+T/N*.85*i,TD=.05+T/N*.85*(N-i),h=h,H_=H_)
def F_(S,x,y,w,h,f,hh,c=(.08,.12),**k): feuille(S,x,y,0,w,h,f,h=hh,coins=c,**k)
G=4.5
def pe26(S,m,h):
    n='e26';H=20.97
    if m: B(S,n,0,0,1,h);B(S,n,18.8,0,24,h);B(S,n,2.4,H+4,6,h);F_(S,0,2*H+8,33.6,47.5,P+n+'/programme.png',int(h*1.6));return 33.6,2*H+8+47.5
    T=2*H+G;F_(S,0,0,33.2,T,P+n+'/programme.png',int(h*1.7));x=33.2+G
    for i,dx in((1,0),(24,14.8+G),(4,29.6+2*G)): B(S,n,x+dx,0,i,h)
    for i,dx in((6,0),(14,29.6+2*G)): B(S,n,x+dx,H+G,i,h)
    return x+68.2-.0,T
def pe25(S,m,h):
    n='e25';H=21.14;d=P+n+'/'
    if m:
        B(S,n,0,0,1,h);B(S,n,18.8,0,44,h);B(S,n,2,H+4,28,h);y=2*H+8;F_(S,0,y,33.6*.66,33.6*.66*2.06,d+'kak.png',int(h*1.6));F_(S,33.6*.66+1.6,y,4.6*1.0,19.7,d+'mp1.png',h);F_(S,33.6-4.6,y,4.6,19.7,d+'mp2.png',h);F_(S,33.6-10.0,y+45.68-19.7-1.8+1.8,10,19.7*.7,d+'aff01.jpg',h);return 33.6,y+45.68
    T=2*H+G;F_(S,0,0,T/2.057,T,d+'kak.png',int(h*1.7));x=T/2.057+G
    for i,dx in((1,0),(44,14.8+G),(28,29.6+2*G)): B(S,n,x+dx,0,i,h)
    F_(S,x,H+G,29.6+G-2.25,(29.6+G-2.25)*0+H,d+'prog_automne.png',h) if 0 else F_(S,x+0,H+G,30.05,H,d+'prog_automne.png',h);F_(S,x+68.2-30.05,H+G,30.05,H,d+'prog_hiver.png',h)
    X=x+68.2+G;F_(S,X,0,4.95,H,d+'mp1.png',h);F_(S,X,H+G,4.95,H,d+'mp2.png',h);return X+4.95,T
def pf(n):
    def f(S,m,h):
        d=P+n+'/';de=d+('menu.png' if n=='f26' else 'dehors.png');st=['story02','story03','story04'] if n=='f26' else ['story01','story02','story03'];po=['post00','story00'] if n=='f26' else ['post02','post05']
        if m:
            w=33.6;F_(S,0,0,w,w*1.414,d+'affiche.png',int(h*1.6));y=w*1.414+4;F_(S,0,y,w,w/2,de,h,pli=.5);y+=w/2+4;s=(w-6)/3
            for i,q in enumerate(st): F_(S,i*(s+3),y,s,s*1.78,d+q+'.jpg',h,ray=.45)
            return w,y+s*1.78
        T=47.;F_(S,0,0,T/1.414,T,d+'affiche.png',int(h*1.7));x=T/1.414+G;a=(T-G)/2;F_(S,x,0,2*a,a,de,h,pli=.5)
        if n=='f26': F_(S,x,a+G,2*a,a,d+'dehors.png',h,pli=.5)
        s=a/1.78;g=(2*a-3*s)/2
        if n=='f25':
            for i,q in enumerate(st): F_(S,x+i*(s+g),a+G,s,a,d+q+'.jpg',h,ray=.45)
            X=x+2*a+G;w=a/1.335
            for i,q in enumerate(po): F_(S,X,i*(a+G),w,a,d+q+'.jpg',h,ray=.45)
            return X+w,T
        X=x+2*a+G
        for i,q in enumerate(['story00','story02','story03','story04']): F_(S,X+(i%2)*(s+G),(i//2)*(a+G),s,a,d+q+'.jpg',h,ray=.45)
        return X+2*s+G,T
    return f
def psou(S,m,h):
    n='sou';H=20.97
    if m: B(S,n,0,0,1,h);B(S,n,18.8,0,32,h);B(S,n,2.4,H+4,8,h);F_(S,0,2*H+8,33.6,47.5,P+n+'/aff_louve.jpg',int(h*1.6));return 33.6,2*H+8+47.5
    T=2*H+G;F_(S,0,0,33.2,T,P+n+'/aff_louve.jpg',int(h*1.7));x=33.2+G
    for i,dx in((1,0),(32,14.8+G),(4,29.6+2*G)): B(S,n,x+dx,0,i,h)
    for i,dx in((8,0),(20,29.6+2*G)): B(S,n,x+dx,H+G,i,h)
    return x+68.2,T
def patr(S,m,h):
    n='atr';H=21.0
    if m: B(S,n,0,0,1,h);B(S,n,18.8,0,24,h);B(S,n,2.4,H+4,8,h);F_(S,0,2*H+8,33.6,47.5,P+n+'/a01.jpg',int(h*1.6));return 33.6,2*H+8+47.5
    T=2*H+G;F_(S,0,0,33.2,T,P+n+'/a01.jpg',int(h*1.7));x=33.2+G
    B(S,n,x,0,1,h);B(S,n,x,H+G,24,h);x+=14.8+G;B(S,n,x,0,8,h);B(S,n,x,H+G,4,h);return x+29.6,T
def ppps(S,m,h):
    n='pps';H=20.99;p=P+n+'/'
    if m: B(S,n,0,0,1,h);B(S,n,18.8,0,32,h);B(S,n,2.4,H+4,16,h);F_(S,0,2*H+8,33.6,47.5,p+'affiche_saison.jpg',int(h*1.6));return 33.6,2*H+8+47.5
    T=2*H+G;F_(S,0,0,33.2,T,p+'affiche_saison.jpg',int(h*1.7));x=33.2+G
    for i,dx in((1,0),(32,14.8+G),(4,29.6+2*G)): B(S,n,x+dx,0,i,h)
    for i,dx in((16,0),(28,29.6+2*G)): B(S,n,x+dx,H+G,i,h)
    return x+68.2,T
PL={'pps':ppps,'sou':psou,'atr':patr,'e26':pe26,'e25':pe25,'f26':pf('f26'),'f25':pf('f25')}
AF={'pps':['aff_dernier-car-pour-kerlaouen','aff_oust-le-loup','aff_madame-personne','aff_les-marees-basses','aff_pluie-d-ete'],'sou':['aff_sayo','aff_keza','aff_louve','aff_noemie','aff_velodrome'],'e26':['aff00','aff03','aff02','aff01','aff04'],'e25':['aff02','aff00','aff03','aff01','aff04']}
CO={'pps':10,'sou':8,'atr':8,'e26':6,'e25':28}
def planche(n,q=1):
    S=Scene();w,t=PL[n](S,0,900//q);a=cadre(S,max(w*1.095,(t+9.5)*1.94),w/2,t/2,.355,(1480,1040),2600,1340,PR[n][1],q);S=Scene();w,t=PL[n](S,1,1100//q);h=int(1100*(t+7.5)/(w+6.5));b=cadre(S,w+6.5,w/2,t/2,.46,(1500,1000),1100,h,PR[n][1],q);return a,b
def affiches(n,q=1):
    S=Scene();L=26.5;H=L*1.416;g=2.8
    for i,f in enumerate(AF[n]): F_(S,(i-2.5)*L+(i-2)*g,0,L,H,P+f'{n}/{f}.jpg',1200//q,c=[(.1,.2),(.22,.1),(.12,.25),(.2,.1),(.1,.1)][i])
    return cadre(S,99,0,H/2,.52,(1560,960),2000,1250,PR[n][1],q)
def compo(n,q=1):
    S=Scene();H=HA[n];N=NP[n];i=CO[n];T=.34 if N<30 else .42 if N<40 else .52
    ouvert(S,0,0,0,A(n,i),A(n,i+1),TG=.05+T/N*.85*i,TD=.05+T/N*.85*(N-i),h=1500//q,H_=H);return cadre(S,40,0,H/2-.2,.78,(1540,930),2000,1250,PR[n][1],q,incl=12)
if __name__=='__main__':
    q=int(sys.argv[1])
    for n in sys.argv[2:]:
        os.makedirs(f's_{n}',exist_ok=True);a,b=planche(n,q);cv2.imwrite(f's_{n}/planche.png',a);cv2.imwrite(f's_{n}/planche-m.png',b)
        if n in AF: cv2.imwrite(f's_{n}/affiches.png',affiches(n,q))
        if n in CO: cv2.imwrite(f's_{n}/compo.png',compo(n,q))
