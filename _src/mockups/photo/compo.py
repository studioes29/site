import cv2,numpy as np
from swap import Y,grain
from m1d import imprime
v,M=imprime('/home/claude/w/m3/t/a06.jpg','/home/claude/w/m3/t/a07.jpg');v=v.astype(np.float32);HH,WW=v.shape[:2]
# la couverture vue par la tranche est au vert d'eau du dos ; le bord de la table reste celui de la photo
L=Y(v)/255;d=np.clip((.46-L)/.14,0,1)*(1-M/255.);yy,xx=np.mgrid[0:HH,0:WW];sol=(yy-1973)-(xx-340)*(2738-1973)/(1572-340);z=(sol<-60).astype(np.float32);d=(d*z)[...,None].astype(np.float32);T=np.float32((163,162,104))*(L*2.35)[...,None];v=v*(1-d)+T*d
v=np.clip(v,0,255).astype(np.uint8);c=v[330:330+2406,340:340+3850];cv2.imwrite('compo.png',cv2.resize(c,(2400,1500),interpolation=cv2.INTER_AREA))
