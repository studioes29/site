import cv2,numpy as np
from swap import *
T=cv2.imread('toile2.png');HH,WW=T.shape[:2];f=lambda P:np.float32([[x/.75+500,y/.75+500] for x,y in P])
QF=f([(397,546),(886.5,138.5),(1680.5,652),(1203,1139)]);QR=f([(197,543),(691,141.5),(1500,650),(966.5,1117.5)])
PF=f([(398,540),(886.5,137.8),(1682,651.6),(1203,1139),(397.5,552.5)]);PR=f([(196.8,538.6),(690.6,140),(1500,648.6),(966.5,1117.5),(198,545.5)])
at=cv2.imread('at1.png');h,w=at.shape[:2]
def recale(poly,exclu=None):
    m=np.zeros((HH,WW),np.uint8);cv2.fillPoly(m,[poly.astype(int)],255)
    if exclu is not None: cv2.fillPoly(m,[exclu.astype(int)],0)
    m=cv2.erode(m,np.ones((15,15)));s=cv2.SIFT_create(6000,contrastThreshold=.02);k1,d1=s.detectAndCompute(cv2.cvtColor(at,6),None);k2,d2=s.detectAndCompute(cv2.cvtColor(T,6),m)
    G=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.7*b.distance];A=np.float32([k1[a.queryIdx].pt for a in G]);B=np.float32([k2[a.trainIdx].pt for a in G])
    H,i=cv2.findHomography(A,B,cv2.USAC_MAGSAC,3);i=i.ravel()>0;e=np.hypot(*(cv2.perspectiveTransform(A[i][None],H)[0]-B[i]).T);print(len(G),i.sum(),'err',np.median(e).round(2),np.percentile(e,95).round(2));return H
def neuf(H,poly,art,sv=60,su=1.6,exclu=None,fixe=None):
    """dans le plan de la couverture : lumière mesurée, lissée le long du dos (les plis et les ombres lui sont parallèles), puis nouveau visuel"""
    sc=1.0;W2,H2=w+160,h+160;P=np.float64([[1,0,80],[0,1,80],[0,0,1]]);Hi=P@np.linalg.inv(H)
    I=cv2.warpPerspective(T,Hi,(W2,H2),flags=cv2.INTER_CUBIC);A=cv2.copyMakeBorder(cv2.GaussianBlur(at,(0,0),.8),80,80,80,80,cv2.BORDER_REPLICATE)
    q=cv2.perspectiveTransform(poly[None].astype(np.float64),Hi)[0];m=np.zeros((H2,W2),np.uint8);cv2.fillPoly(m,[q.astype(int)],255)
    if exclu is not None:
        qx=cv2.perspectiveTransform(exclu[None].astype(np.float64),Hi)[0];cv2.fillPoly(m,[qx.astype(int)],0)
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);U=(xx-80)/w*2-1;V=(yy-80)/h*2-1;U=np.clip(U,-1,1);V=np.clip(V,-1,1)
    D,S=lumiere(I,A,cv2.erode(m,np.ones((9,9))),U,V,S_=(3,3),D_=(2,2));
    if fixe: D,S=np.full_like(D,fixe[0]),np.full_like(S,fixe[1])
    print('  moyennes',D[m>0].mean(),S[m>0].mean());a=Y(A.astype(np.float32)/255);pr=D+S*a;i=Y(I.astype(np.float32)/255)
    g=cv2.morphologyEx(a,cv2.MORPH_GRADIENT,np.ones((3,3)))
    wt=((m>250)*np.clip(pr,.02,1)*np.exp(-(g/.05)**2)).astype(np.float32);bl=lambda z:cv2.GaussianBlur(z.astype(np.float32),(0,0),sigmaX=su,sigmaY=sv)
    R=bl(np.clip(i/np.maximum(pr,.02),0,2)*wt)/np.maximum(bl(wt),1e-4)
    # nouvelle couverture calée sur les bords visibles
    x0,x1=q[:,0].min(),q[:,0].max();y0,y1=q[:,1].min(),q[:,1].max();print('  visible',x0-80,x1-80,y0-80,y1-80)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[art.shape[1],0],[art.shape[1],art.shape[0]],[0,art.shape[0]]]),np.float32(q))
    N=cv2.warpPerspective(cv2.GaussianBlur(art,(0,0),.5),M,(W2,H2),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    n=(D[...,None]*255+S[...,None]*N)*R[...,None]
    rg=np.random.default_rng(11).standard_normal((H2,W2)).astype(np.float32);rg=cv2.GaussianBlur(rg,(0,0),1.1);n+=(rg/rg.std()*2.1)[...,None]
    out=cv2.warpPerspective(n,np.linalg.inv(Hi),(WW,HH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return out
def aa(poly,exclu=None):
    m=np.zeros((HH,WW),np.uint8);cv2.fillPoly(m,[np.round(poly*256).astype(np.int32)],255,cv2.LINE_AA,8);return m.astype(np.float32)[...,None]/255
def cotes(I,N):
    """la tranche de la pile : chaque exemplaire remontre le bord de la couverture ; on reprend la nouvelle, avec l'ombre mesurée sur la photo"""
    a=f([(198,540)])[0];b=f([(966,1108)])[0];X=np.arange(int(a[0]),int(b[0])+8);t=(X-a[0])/(b[0]-a[0]);y=a[1]+t*(b[1]-a[1])
    B=[(7.5,12.5),(26,31),(36,43),(49,55.5),(66,74.5),(78,88.5)];B=[l+t*(r-l) for l,r in B];mxf=X.astype(np.float32);out=N.copy()
    ech=lambda im,d:cv2.remap(im,np.repeat(mxf[None],d.shape[0],0),(y[None]+d).astype(np.float32),cv2.INTER_LINEAR)
    for k in range(5):
        h=B[k+1]-B[k];n=int(np.ceil(h.max()*3))+1;q=np.linspace(0,1,n)[:,None];d=B[k][None]+q*h[None];src=B[0][None]-(1-q)*h[None]-.6
        o=ech(I,d).astype(np.float32);ot=ech(I,src).astype(np.float32);r=(Y(o)+6)/(Y(ot)+6);r=np.clip(r,.1,1.6)
        import scipy.ndimage as nd
        r=nd.median_filter(r,(1,61));r=cv2.GaussianBlur(r,(0,0),sigmaX=25,sigmaY=.6);nv=ech(N,src)*r[...,None]
        # retour dans l'image, colonne par colonne
        y0,y1=int((y+B[k]).min())-1,int((y+B[k+1]).max())+2;gy=np.arange(y0,y1)[:,None];qq=((gy-y[None]-B[k][None])/h[None]);mp=(qq*(n-1)).astype(np.float32)
        w2=cv2.remap(nv,np.repeat(np.arange(len(X),dtype=np.float32)[None],len(gy),0),mp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);px=h[None]
        al=np.clip(qq*px+.5,0,1)*np.clip((1-qq)*px+.5,0,1);al=al[...,None].astype(np.float32);z=out[y0:y1,X[0]:X[-1]+1];z[:]=z*(1-al)+w2*al
    return out,y+B[0],y+B[-1],X
def table(V,I,objets,cible):
    """la table change de couleur : on garde les ombres et le grain de la photo"""
    F=I.astype(np.float32);pk=(F[...,2]-F[...,0])/np.maximum(F[...,2],1);al=np.clip((pk-.07)/.1,0,1)*(1-objets);al=al.astype(np.float32);sur=(cv2.erode((al>.98).astype(np.uint8),np.ones((9,9)))).astype(np.float32)
    L=Y(F);bl=lambda z,s:cv2.GaussianBlur(z,(0,0),s)
    q=cv2.resize(L*sur,None,fx=.25,fy=.25,interpolation=3);qs=cv2.resize(sur,None,fx=.25,fy=.25,interpolation=3);lis=cv2.resize(bl(q,4)/np.maximum(bl(qs,4),1e-3),(WW,HH),interpolation=cv2.INTER_CUBIC)
    dep=cv2.resize(bl(q,14)/np.maximum(bl(qs,14),1e-3),(WW,HH),interpolation=cv2.INTER_CUBIC)
    near=np.clip(cv2.resize(bl(1-qs,8),(WW,HH))*3,0,1);lis=dep*(1-near)+lis*near;L0=np.percentile(L[sur>0],90);r=np.clip(lis/L0,0,1.15)**.92
    gr=grain(I,(1000,360,1350,600),(HH,WW),1.);n=np.float32(cible)[None,None]*r[...,None]+gr
    return V*(1-al[...,None])+n*al[...,None]
if __name__=='__main__':
    art=cv2.resize(cv2.imread('/home/claude/w/m3/t/a01.jpg'),(1692,2400));V=T.astype(np.float32);Z=np.load('m2h.npz');HF,HR=Z['HF'],Z['HR']
    fr=neuf(HF,QF,art);re=neuf(HR,QR,art,exclu=QF,fixe=(.165,.745),su=1.4,sv=40)
    mf=aa(PF);mr=aa(PR)
    V=V*(1-mr)+re*mr;V,b0,b1,X=cotes(T,V);V=V*(1-mf)+fr*mf
    cote=np.vstack([np.stack([X,b0],1),np.stack([X,b1],1)[::-1]]).astype(np.float32);ob=np.maximum(np.maximum(mf,mr),aa(cote))[...,0]
    F=V;k=np.float32([.97,.99,1.0]);lum=Y(T.astype(np.float32));pk=(T[...,2].astype(np.float32)-T[...,0])/np.maximum(T[...,2],1);pap=((1-ob)*(1-np.clip((pk-.07)/.1,0,1)))[...,None];pap=pap.astype(np.float32);lp=np.where(lum<95,lum*.55+42,lum)[...,None]*k;V=V*(1-pap)+lp*pap
    for n,c in {'eau':(166,172,122)}.items():
        O=np.clip(table(V,T,ob,c),0,255).astype(np.uint8);cv2.imwrite('s2_%s.png'%n,O);cv2.imwrite('s2.jpg',cv2.resize(O[500:2300,500:3000],None,fx=.75,fy=.75,interpolation=3))
