import sys;sys.path.insert(0,'/home/claude/w/ecr');from filme import *;import cv2,numpy as np,films_pie as fp,films_fil as ff
exec(open('/home/claude/w/ecr/ident_sites.py').read().split("with sync_playwright() as p:")[0].split("ff\n",1)[1])
P=lambda im,x,y,W,H,k,L,o:w(recadre(im,round(x*k),round(y*k),round(W*k),round(H*k),L),o)
E_=cv2.imread('_e.png');P(E_,955,236,400,296,3,1000,D+'fill/img/corde.webp')
O=D+'pierceval-tattoo/img/';P(cv2.imread('_m.png'),836,212,330,244,3,1000,O+'trait.webp');P(cv2.imread('/home/claude/w/pr/pie/cadeau_pdf.png'),44,196,660,489,1,900,O+'chiffres.webp')
P(cv2.imread('_m.png'),838,163,330,296,3,1000,O+'trait.webp')
with sync_playwright() as p:
    f=Film(p,1440,900,3,routes=fp.RT,ini=fp.INI);f.va(fp.B+'/',1500);g=f.g
    g.evaluate("""()=>{const d=document.createElement('div');d.innerHTML='<div id="z1" style="padding:20px;width:max-content;font:700 300px/1 Antonio;color:#e68dca">100 €</div>';d.style.cssText='position:absolute;left:0;top:0;z-index:99999';document.querySelectorAll('body>*').forEach(e=>e.style.display='none');document.documentElement.style.background=document.body.style.background='transparent';const s=document.createElement('style');s.textContent='body::before,body::after,html::before{display:none!important}';document.head.append(s);document.body.append(d)}""");g.wait_for_timeout(500);g.locator('#z1').screenshot(path='_n.png',omit_background=True);a=rogne('_n.png');k=900/a.shape[1];w(cv2.resize(a,None,fx=k,fy=k,interpolation=3),O+'chiffres.webp',101);f.b.close()
