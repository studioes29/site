import sys,os,time;from scene import *
P='/home/claude/w/pr/';W,H=1600,1000;D=11.0;L=17.0;G=2.1
C={'pps':('#DE8B78',[['post_oust-le-loup','post_vous-etes-ici','story_les-marees-basses'],['story_le-bal-des-moufles','post_madame-personne','post_petit-phare'],['post_dernier-car-pour-kerlaouen','story_le-discours-du-temoin','post_carton']],(1,-1,1)),
   'e26':('#CBDDE8',[['post00','post04','post01'],['post03','aff01','post02'],['post05','story01']],(1,-1,1)),
   'e25':('#DDE6CB',[['post00','post01','post03'],['story00','post02'],['story03','story01']],(1,-1,1)),
   'f26':('#F0D2BE',[['story00','story02'],['story01','post00'],['story03','story04']],(1,-1,1)),
   'f25':('#C4CBE0',[['post01','story01'],['story03','post05'],['post00','post02','post03']],(1,-1,1))}
def image(n,t,base,W=W,H=H,spp=9,nl=2,na=2,rl=3):
    tab,cols,sens=C[n];S=Scene();S.tx,S.k=base.tx,base.k
    for c,(li,s) in enumerate(zip(cols,sens)):
        ims=[(S.tex(P+f'{n}/{x}.jpg',h=round(1000*W/1600)),L*(lambda q:q[0]/q[1])(T_[(n,x)])) for x in li];per=sum(h+G for _,h in ims);y0=((t/D*s)%1)*per-per+[-6,3,-17][c]
        for r in range(-1,3):
            y=y0+r*per
            for k,(i,h) in enumerate(ims):
                if -36<y+h and y<34:
                    o=S.obj((c-1)*(L+G)-L/2,y,0,h);x=np.linspace(0,L,25);e=.10+.05*((k*7+c*3)%3);z=e+[.16,.05,.10][(k+c)%3]*(2*x/L-1)**2;S.cur(o,x,z,i,i);o['ray']=.9 if n[0]!='f' else .9
                y+=h+G
    cam=cam_dessus(0,-1,3*L+3.2*G,W,H,incl=6);la=[.82,0,7.4,0,.82,-3.2-.82*9+.8+4]
    return S.rendu(W,H,cam,la,lin(tab),spp=spp,nl=nl,na=na,gmode=1,gs=44*W/1600,seed=1,rl=rl,ks=.2)
T_={}
import glob
for n in C:
    for f in glob.glob(P+n+'/*.jpg'): q=cv2.imread(f).shape;T_[(n,os.path.basename(f)[:-4])]=q[:2]
if __name__=='__main__':
    if sys.argv[1]=='essai':
        o=[]
        for n in ['pps']:
            b=Scene();t0=time.time();o+=[sortie(image(n,t,b,640,400),expo=1.02,grain=.008) for t in(0,3.5,7)];print(time.time()-t0)
        cv2.imwrite('p.png',np.vstack([np.hstack(o[i:i+3]) for i in range(0,3,3)]))
    else:
        n=sys.argv[1];d='p_'+n;os.makedirs(d,exist_ok=True);b=Scene();N=round(D*30)
        for i in range(N):
            if not os.path.exists(f'{d}/{i:04d}.jpg'): cv2.imwrite(f'{d}/{i:04d}.jpg',sortie(image(n,i/30,b,spp=4,rl=4),expo=1.02,grain=.006),[1,96])
        print(n,'fini')
