import cv2
S='/home/claude/site/projets/kerlaouen/img/'
for n,s in(('avant','/home/claude/w/hw/c/cahier.png'),('avec','/home/claude/w/ecr/s_ker/avec.png')):
    a=cv2.imread(s);print(n,a.shape);a=cv2.resize(a,(1260,1575),interpolation=3) if a.shape[1]!=1260 else a
    cv2.imwrite(S+n+'.webp',a,[64,91]);cv2.imwrite(S+n+'-900.webp',cv2.resize(a,(900,1125),interpolation=3),[64,88])
