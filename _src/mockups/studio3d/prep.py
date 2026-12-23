import sys,os
from PIL import Image
S=sys.argv[1];O='/home/claude/site/projets/mjc-la-marelle/img/'
J={'hero':('cover',2400),'carte':('carte',960),'coverm':('cover-m',1600),'avant':('avant',1200),'apres':('apres',1200),'macro':('macro',2000),'planche':('planche',2600),'planchem':('planche-m',1100)}
for a,(b,w) in J.items():
    im=Image.open('/home/claude/w/m3/%s/%s.png'%(S,a)).convert('RGB')
    if b=='carte': im=im.resize((960,1200),Image.LANCZOS)
    elif im.width!=w: im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS)
    im.save(O+b+'.webp',quality=86,method=6)
    if b in('avant','apres','macro','planche'): im.resize((900,round(900*im.height/im.width)),Image.LANCZOS).save(O+b+'-900.webp',quality=84,method=6)
    if b=='carte': im.resize((480,600),Image.LANCZOS).save(O+'carte-480.webp',quality=86,method=6)
im=Image.open('/home/claude/w/m3/%s/hero.png'%S).convert('RGB');h=round(im.width*630/1200);im.crop((0,(im.height-h)//3,im.width,(im.height-h)//3+h)).resize((1200,630),Image.LANCZOS).save(O+'og.jpg',quality=88)
for f in sorted(os.listdir(O)): print(f,os.path.getsize(O+f)//1024,end=' | ')
