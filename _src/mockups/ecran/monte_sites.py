import sys;from PIL import Image
D='/home/claude/site/projets/';SL={'pie':'pierceval-tattoo','fil':'fill','flz':'flouz','pli':'plateforme-interne','ker':'kerlaouen'}
def w(im,p,q=90): im.save(p,quality=q,method=6)
for n in sys.argv[1:]:
    I=D+SL[n]+'/img/';o=lambda f:Image.open(f'/home/claude/w/ecr/s_{n}/{f}.png').convert('RGB')
    for f in('cover','cover-m','cover-43'): w(o(f),I+f+'.webp',91)
    c=o('carte');w(c,I+'carte.webp',91);w(c.resize((480,768),3),I+'carte-480.webp',88)
    k=o('cover-43');w(k.resize((800,650),3),I+'cover-800.webp',88);w(k.resize((480,390),3),I+'cover-480.webp',88)
    a=o('planche');w(a,I+'planche.webp');w(a.resize((900,round(a.height*900/a.width)),3),I+'planche-900.webp',86);w(o('planche-m'),I+'planche-m.webp')
    g=o('cover');h=round(g.width*630/1200);y=round((g.height-h)*.45);g.crop((0,y,g.width,y+h)).resize((1200,630),3).save(I+'og.jpg',quality=90);print(n)
