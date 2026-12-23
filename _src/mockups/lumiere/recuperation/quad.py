import cv2,numpy as np
def affine_bords(im,q,r=14):
    """cale chaque côté du quadrilatère sur le bord réel (plus fort contraste le long des normales)"""
    g=cv2.GaussianBlur(im,(0,0),1.0).astype(np.float32);q=np.float64(q);L=[]
    for a in range(4):
        p0,p1=q[a],q[(a+1)%4];d=p1-p0;n=np.array([-d[1],d[0]])/np.linalg.norm(d);P=[]
        for t in np.linspace(.08,.92,60):
            c=p0+d*t;s=np.arange(-r,r+.01,.5);X=(c[0]+n[0]*s).astype(np.float32)[None];Y=(c[1]+n[1]*s).astype(np.float32)[None]
            v=cv2.remap(g,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0];e=np.abs(v[4:]-v[:-4]).sum(-1)
            k=e.argmax()
            if e[k]>18: P.append(c+n*s[k+2])
        P=np.float64(P)
        if len(P)<12: L.append((p0,d/np.linalg.norm(d)));continue
        for _ in range(4):
            m=np.median(P,0);u=np.linalg.svd(P-P.mean(0))[2][0];dist=np.abs((P-P.mean(0))@np.array([-u[1],u[0]]));P=P[dist<=max(.6,np.percentile(dist,75))]
        L.append((P.mean(0),np.linalg.svd(P-P.mean(0))[2][0]))
    R=[]
    for a in range(4):
        (p,u),(r_,v)=L[a-1],L[a];t=np.linalg.solve(np.c_[u,-v],r_-p);R.append(p+u*t[0])
    return np.float64(R)
def plat(src,q,W,H,out=None,r=14,rentre=1.2,affine=True,net=.5):
    im=cv2.imread(src) if isinstance(src,str) else src
    Q=affine_bords(im,q,r) if affine else np.float64(q);c=Q.mean(0);Q=Q-(Q-c)/np.linalg.norm(Q-c,axis=1)[:,None]*rentre*1.4
    M=cv2.getPerspectiveTransform(np.float32(Q),np.float32([[0,0],[W,0],[W,H],[0,H]]));v=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    if net: v=cv2.addWeighted(v,1+net,cv2.GaussianBlur(v,(0,0),1.5),-net,0)
    if out: cv2.imwrite(out,v)
    d=np.abs(Q-np.float64(q)).max();print(out,'écart max %.1f'%d);return v
