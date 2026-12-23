import sys,os,time;from flip import *
os.makedirs('f',exist_ok=True);b=Scene();N=round(DUREE*30);t0=time.time();FD=12
part,tot=int(sys.argv[1]),int(sys.argv[2])
for i in range(N):
    if i%tot!=part or os.path.exists(f'f/{i:04d}.jpg'):continue
    t=i/30;fixe=t<=T0 or t>=T0+(NL-1)*PAS+DU
    r=image(t,b,spp=9) if fixe else image(t,b,spp=1,sub=9,nl=2,na=2)
    cv2.imwrite(f'f/{i:04d}.jpg',sortie(r,expo=1.02,grain=.006),[1,96])
print(N,time.time()-t0)
