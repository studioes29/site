from PIL import Image;import os
O='/home/claude/site/projets/mjc-la-marelle/img/'
for f in os.listdir(O):
    if f.endswith('.webp') or f.endswith('.jpg'): os.remove(O+f)
def s(a,b,w,petit=True,q=88):
    im=Image.open('/home/claude/w/mk/'+a+'.png').convert('RGB')
    if im.width!=w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+b+'.webp',quality=q,method=6)
    if petit: im.resize((900,round(im.height*900/im.width)),Image.LANCZOS).save(O+b+'-900.webp',quality=86,method=6)
s('H_cover','cover',2600,False);s('H_coverm','cover-m',1700,False);s('H_c43','cover-43',1600,False);s('H_carte','carte',960,False)
s('couv','couv',2200);s('compo','compo',2400);s('planche','planche',2600);s('planchem','planche-m',1100,False)
Image.open(O+'carte.webp').resize((480,600),Image.LANCZOS).save(O+'carte-480.webp',quality=86,method=6)
im=Image.open('/home/claude/w/mk/H_cover.png').convert('RGB');im.crop((0,18,2600,18+1365)).resize((1200,630),Image.LANCZOS).save(O+'og.jpg',quality=88)
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O))})
