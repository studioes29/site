from pf import *
def menu25(q=1):
    S=Scene();d=P+'f25/';w,h=29.6,14.8;r0=0;F_(S,0,0,w,h,d+'dedans.png',1500//q,pli=.5)
    a=np.radians(-6.6);x,y=.172*w,.715*h;feuille(S,x,y,-6.6,w,h,d+'dehors.png',h=1500//q,coins=(.12,.35),pli=.5,creux=.3,z0=.34)
    return cadre(S,47,17.2,12.1,.74,(1540,930),2000,1250,PR['f25'][1],q,incl=12)
if __name__=='__main__': cv2.imwrite('s_f25/menu.png',menu25(int(sys.argv[1])))
