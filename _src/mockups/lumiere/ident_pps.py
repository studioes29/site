from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
P='/home/claude/w/pr/pps/';J,V,B,R,C='#F9BE3C','#052E2A','#A9D9ED','#D9301F','#FDEFD8'
g=Image.open(P+'grande.png').convert('RGBA');p=Image.open(P+'petite.png').convert('RGBA');F=lambda s:ImageFont.truetype(P+'Sansita-Black.ttf',s)
def pose(im,o,h,x,y): o=o.resize((round(o.width*h/o.height),h),3);im.paste(o,(round(x),round(y)),o);return o.width
def nombre(d,t,x,base,haut,c):
    f=F(1000);b=f.getbbox(t,anchor='ls');s=haut/(-b[1]);f=F(round(1000*s));b=f.getbbox(t,anchor='ls');d.text((x-b[0],base),t,font=f,fill=c,anchor='ls');return b[2]-b[0]
S=2
# l'heure : le soir une grande chaise, le jour une petite
W,H=1980,900;im=Image.new('RGB',(W,H),V);d=ImageDraw.Draw(im);X=1130;d.rectangle((X,0,W,H),fill=B)
def soir(x,base,h):  # proportions relevées sur la page : 20 = 258 de haut, chaise 408, assise à 200
    k=h/258;w=nombre(d,'20',x,base,h,C);cw=pose(im,g,round(408*k),x+w-12*k,base-393*k);d2=ImageDraw.Draw(im);nombre(d2,'30',x+w+88*k,base-195*k,84*k,C);return w-12*k+cw
soir(150,640,295)
def jour(x,base,h):
    w=nombre(d,'15',x,base,h,V);return w+pose(im,p,round(h*1.02),x+w-8,base-h*.99)
import numpy as np
jour(X+105,640,270);im.save('heure.png')
# un objet posé sur la chaise
a=Image.open(P+'aff_madame-personne.jpg').convert('RGB');w=1010;a.crop((330,30,330+w,30+round(w*900/972))).resize((972,900),3).save('objet.png')
# la salle : 180 places
im=Image.new('RGB',(972,900),J);n=9;h=88;s=p.resize((round(p.width*h/p.height),h),3);dx=972/n
for r in range(8):
    for c in range(n): im.paste(s,(round(dx*(c+.5)-s.width/2),round(26+r*112)),s)
im.save('salle.png')
# le nom, en tracés
T=TTFont(P+'Sansita-Black.ttf');gs=T.getGlyphSet();cm=T.getBestCmap();kern=0
def trace(t,x,y,k,c):
    o='';
    for ch in t:
        q=gs[cm[ord(ch)]];pen=SVGPathPen(gs);q.draw(pen);o+=f'<path transform="translate({x:.1f} {y}) scale({k:.4f} {-k:.4f})" d="{pen.getCommands()}"/>';x+=q.width*k*.985
    return o,x
a,xa=trace('La Petite',0,150,.18,V);b,xb=trace('Scène',0,325,.18,V);w=max(xa,xb)
open('nom.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} 335" fill="{V}">{a}{b}</svg>')
bw=[(J,30),(V,22),(B,22),(R,12),(C,14)];x=0;o=''
for c,l in bw: o+=f'<rect x="{x}" width="{l+.3}" height="100" fill="{c}"/>';x+=l
open('couleurs.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" preserveAspectRatio="none">{o}</svg>')
