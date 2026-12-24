import cv2
S='/home/claude/site/projets/plateforme-interne/img/'
a=cv2.imread(__file__.rsplit('/',1)[0]+'/papier-devis.webp');h,w=a.shape[:2];b=a[0:1300,0:1040];b=cv2.resize(b,(1260,1575),interpolation=2);cv2.imwrite('/tmp/av.png',b);cv2.imwrite(S+'avant.webp',b,[64,90]);cv2.imwrite(S+'avant-900.webp',cv2.resize(b,(900,1125),interpolation=3),[64,88])
