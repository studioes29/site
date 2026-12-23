import cv2,numpy as np
from psd_tools import PSDImage
W,H=3000,2000
D2=np.float64([1035.3,730.5,2048.95,1502.48,1591.98,1904.77,574.7,1100.5]).reshape(4,2)
D1=np.float64([1312.95,164.29,2299.55,866.07,1876.34,1241.52,883.48,504.02]).reshape(4,2)
c=np.float64([W/2,H/2])
def hom(q,a,b): return cv2.findHomography(np.float64([[0,0],[a,0],[a,b],[0,b]]),q-c)[0]
# focale : r1.r2=0 ; rapport longueur/largeur : |r1|=|r2|
for n,q in(('D1',D1),('D2',D2)):
    h=hom(q,1,1); f2=-(h[0,0]*h[0,1]+h[1,0]*h[1,1])/(h[2,0]*h[2,1]); 
    n1=(h[0,0]**2+h[1,0]**2)/f2+h[2,0]**2; n2=(h[0,1]**2+h[1,1]**2)/f2+h[2,1]**2
    print(n,'f',np.sqrt(abs(f2)),np.sign(f2),'ratio',np.sqrt(n1/n2))
