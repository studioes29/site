import sys,cv2,os,numpy as np;from PIL import Image
D='/home/claude/site/projets/';SL={'e26':'ellipse-saison-septembre-decembre-2026','e25':'ellipse-saison-2025-2026','f26':'festin-d-mouettes-2026','f25':'festin-d-mouettes-2025','sou':'la-soute','atr':'atrium'};O='/home/claude/w/src4/'
def w(im,p,q=90): im.save(p,quality=q,method=6)
def deux(im,p):
    w(im,p+'.webp');w(im.resize((900,round(im.height*900/im.width)),3) if im.width>900 else im,p+'-900.webp',86)
def ratio(im,r,cx=.5,cy=.5):
    W,H=im.size
    if W/H>r: n=round(H*r);x=round((W-n)*cx);return im.crop((x,0,x+n,H))
    n=round(W/r);y=round((H-n)*cy);return im.crop((0,y,W,y+n))
for n in sys.argv[1:]:
    I=D+SL[n]+'/img/';o=lambda f:Image.open(f's_{n}/{f}.png').convert('RGB')
    for f in('cover','cover-m','cover-43'): w(o(f),I+f+'.webp',91)
    c=o('carte');w(c,I+'carte.webp',91);w(c.resize((480,768),3),I+'carte-480.webp',88)
    k=o('cover-43');w(k.resize((800,650),3),I+'cover-800.webp',88);w(k.resize((480,390),3),I+'cover-480.webp',88)
    a=o('planche');deux(a,I+'planche');w(o('planche-m'),I+'planche-m.webp',90)
    g=ratio(o('cover'),1200/630,cy=.45).resize((1200,630),3);g.save(I+'og.jpg',quality=90)
    if n[0]=='e' or n in('sou','atr'):
        for f in('affiches','compo')[n=='atr':]: deux(o(f),I+f)
    if n=='f25': deux(o('menu'),I+'menu')
    p=lambda f:Image.open(O+SL[n]+'/'+f+'.webp').convert('RGB')
    for x in {'e25':[('panneau','s25',.8,.5),('kakemono','s25d',.8,.5)],'f25':[('affiche','f25',.8,.5),('coloriage','f25d',.8,.5),('bache','f25b',1.6,.5)],'f26':[('affiche','mur',1.6,.35),('menu','depliant-m',1.6,.55)],'e26':[]}.get(n,[]): deux(ratio(p(x[1]),x[2],cy=x[3]),I+x[0])
    print(n)
