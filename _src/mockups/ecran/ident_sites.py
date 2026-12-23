import sys;sys.path.insert(0,'/home/claude/w/ecr');from filme import *;import cv2,numpy as np,films_pie as fp,films_fil as ff
D='/home/claude/site/projets/'
def w(im,p,q=92): cv2.imwrite(p,im,[64,q]);print(p.split('projets/')[1],im.shape)
def rogne(f,p=8):
    a=cv2.imread(f,-1);ys,xs=np.where(a[...,3]>6);return a[max(0,ys.min()-p):ys.max()+p,max(0,xs.min()-p):xs.max()+p]
def bandes(p,C): open(p,'w').write('<svg preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" width="800" height="400">'+''.join(f'<rect x="{i*800//len(C)}" width="{800//len(C)+1}" height="400" fill="{c}"/>' for i,c in enumerate(C))+'</svg>')
def recadre(im,x,y,W,H,L):
    c=im[y:y+H,x:x+W];return cv2.resize(c,(L,round(L*H/W)),interpolation=cv2.INTER_AREA if W>L else cv2.INTER_CUBIC)
with sync_playwright() as p:
    O=D+'pierceval-tattoo/img/'
    f=Film(p,1440,900,3,routes=fp.RT,ini=fp.INI);f.va(fp.B+'/',2500);g=f.g
    g.evaluate("""()=>{const d=document.createElement('div');d.id='zz';d.innerHTML='<div id="z1" style="padding:20px;width:max-content;font:700 150px/.98 Rubik;letter-spacing:-.035em;color:#2a1530">Tatouage<br>&amp; piercing<br><span style="font:italic 400 160px/.95 Instrument Serif;letter-spacing:-.02em;color:#c55aa6">depuis 1995</span></div><div id="z2" style="padding:20px;width:max-content;color:#e68dca"><svg style="width:560px;height:490px;fill:currentColor" viewBox="0 0 1310 1148"><use href="#logo"/></svg></div>';d.style.cssText='position:absolute;left:0;top:0;z-index:99999';document.querySelectorAll('body>*').forEach(e=>{if(!e.querySelector('#logo')&&e.id!='logo')e.style.display='none'});document.documentElement.style.background=document.body.style.background='transparent';const s=document.createElement('style');s.textContent='body::before,body::after,html::before{display:none!important}';document.head.append(s);document.body.append(d)}""")
    g.wait_for_timeout(500)
    for i,n in((1,'titre'),(2,'badge')): g.locator(f'#z{i}').screenshot(path=f'_{n}.png',omit_background=True);a=rogne(f'_{n}.png');k=1400/a.shape[1];w(cv2.resize(a,None,fx=min(1,k),fy=min(1,k),interpolation=3),O+n+'.webp',101)
    f.b.close();bandes(O+'couleurs.svg',['#1C0F1F','#351D3A','#E68DCA','#ECE6DF'])
    f=Film(p,1440,900,3,routes=fp.RT,ini=fp.INI);f.va(fp.B+'/',2500);f.g.evaluate("document.getElementById('__c').remove()");f.g.screenshot(path='_h.png');h=cv2.imread('_h.png');print(h.shape);cv2.imwrite('/tmp/h1.png',cv2.resize(h,(1440,900)));f.b.close()
    O=D+'fill/img/'
    f=Film(p,1440,900,3,routes=ff.RT);f.va(ff.B+'/',3500);f.g.evaluate("document.getElementById('__c').remove()");f.g.screenshot(path='_f.png')
    print(f.g.evaluate("()=>{const s=document.querySelector('header svg,nav svg,a svg');return s.outerHTML.slice(0,1500)+'||'+getComputedStyle(s).color+[...s.querySelectorAll('path,g')].map(e=>getComputedStyle(e).stroke+'/'+getComputedStyle(e).fill).join(' ')}"));f.b.close()
    f=Film(p,1440,900,3,routes=ff.RT);f.va(ff.B+'/espace/?demo',4000);f.g.evaluate("document.getElementById('__c').remove()");f.g.screenshot(path='_e.png');f.b.close()
