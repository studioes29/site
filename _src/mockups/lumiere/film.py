import sys,os,time,json;import flip as X;from flip import *
C=json.loads(sys.argv[1]);D=C.pop('sortie');X.regle(**C);os.makedirs(D,exist_ok=True);b=Scene();N=round(X.DUREE*30);t0=time.time()
for i in range(N):
    if os.path.exists(f'{D}/{i:04d}.jpg'):continue
    t=i/30;fixe=t<=X.T0 or t>=X.T0+(X.NL-1)*X.PAS+X.DU
    r=X.image(t,b,spp=9) if fixe else X.image(t,b,spp=1,sub=9,nl=2,na=2)
    cv2.imwrite(f'{D}/{i:04d}.jpg',sortie(r,expo=1.02,grain=.006),[1,96])
print(N,time.time()-t0,'fini')
