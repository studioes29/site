import numpy as np,cv2,random
from playwright.sync_api import sync_playwright as P
D='/home/claude/w/hw/node_modules/@fontsource/';F={'A':'homemade-apple','B':'over-the-rainbow','C':'nothing-you-could-do','D':'reenie-beanie','E':'just-me-again-down-here'}
W,H=1870,2420;U=55   # 17 x 22 cm, 5 mm = 55 px
R=random.Random(5)
css=''.join(f"@font-face{{font-family:{k};src:url('{D}{v}/files/{v}-latin-400-normal.woff2')}}" for k,v in F.items())
def m(t,x,y,f,s,c,r=0,o=1):
    out='';
    return f'<div style="position:absolute;left:{x}px;top:{y}px;font:{s}px/1 {f};color:{c};white-space:nowrap;transform:rotate({r+R.uniform(-.7,.7)}deg);transform-origin:0 100%;opacity:{o}">'+''.join(f'<span style="display:inline-block;transform:translateY({R.uniform(-3,3):.1f}px) rotate({R.uniform(-1.6,1.6):.1f}deg);margin-right:.34em">{w}</span>' for w in t.split(' '))+'</div>'
X=(150,640,1230,1545);BL,BK,GR,RG='#1f3fa8','#23242c','#5c5f68','#c4281f'
L=[]
def lig(y,f,s,c,*t,dy=0):
    for x,a in zip(X,t):
        if a: L.append(m(a,x+R.uniform(-6,10),y-s*.80+R.uniform(-5,5),f,s,c,R.uniform(-.6,.4)))
Y=lambda n:200+n*2.0*U
for x,t in zip(X,('Nom','Matériel','Parti','Rendu')): L.append(m(t,x,Y(0)-60,'B',74,BK))
L.append(m('mardi 7',X[0]-10,Y(1)-52,'A',58,BL))
lig(Y(2),'A',60,BL,'Jeanne','paddle 11','14h00','16h10');lig(Y(3),'A',60,BL,'Alix M.','paddles 6 et 7','14h20','16h10')
lig(Y(4),'C',70,BK,'Titouan','combi 45','17h40','')
L.append(m('mercredi 8',X[0]-10,Y(5)-52,'B',74,BL))
lig(Y(6),'B',78,BL,'Nolwenn','combi 42','9h18','');lig(Y(7),'B',78,BL,'','paddle 2','9h18','')
lig(Y(8),'D',96,GR,'Malo','gilet 84','10h05','');lig(Y(9),'D',96,GR,'','paddle 4 (ou 14)','','')
L.append(m('Erwan rend tout ce soir',X[0],Y(10)-60,'C',68,BL))
red=m('qui a le 42 ???',700,Y(11)+18,'E',150,RG,-4)
st=''.join(f'<path d="M{a} {b}C{a+90} {b-7} {a+200} {b+9} {c} {b-4}" stroke="{k}" stroke-width="4.5" fill="none"/>' for a,b,c,k in((140,Y(2)-16,1790,BL),(140,Y(3)-18,1800,BL)))
tab=f'<path d="M120 {Y(0)+34}L1800 {Y(0)+28}M612 110L606 2300M1196 112L1200 2300M1512 108L1508 2300" stroke="{BK}" stroke-width="4" opacity=".75" fill="none"/><path d="M700 {Y(11)+190}C900 {Y(11)+168} 1250 {Y(11)+140} 1530 {Y(11)+128}" stroke="{RG}" stroke-width="9" fill="none" stroke-linecap="round"/>'
def html(encre): 
    grid=f'background:#fbfaf4 linear-gradient(#b9c9e4 0 2px,transparent 2px) 0 {U//2}px/{U}px {U}px,#fbfaf4;'
    g=f'<div style="position:absolute;inset:0;background-image:linear-gradient(#a9bfe0 0 2px,transparent 2px),linear-gradient(90deg,#a9bfe0 0 2px,transparent 2px);background-size:{U}px {U}px;background-position:20px 25px"></div>'
    return f'<meta charset=utf-8><style>{css}body{{margin:0;width:{W}px;height:{H}px;background:#fcfbf5;position:relative;overflow:hidden}}</style>'+(g if not encre else f'<style>body{{background:#fff}}</style><svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{tab}{st}</svg>'+''.join(L)+red)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':W,'height':H})
    for n in(0,1): open('_p.html','w').write(html(n));g.goto('file:///home/claude/w/hw/c/_p.html');g.wait_for_timeout(500);g.screenshot(path=f'l{n}.png')
pap=cv2.imread('l0.png').astype(np.float32)/255;enc=cv2.imread('l1.png').astype(np.float32)/255
rng=np.random.default_rng(3)
def br(k,seed): 
    r=np.random.default_rng(seed);o=np.zeros((H,W),np.float32);a=1
    for i in range(4 if k>8 else 2): n=r.normal(0,1,(H//(k>>i)+3,W//(k>>i)+3)).astype(np.float32);o+=a*cv2.resize(n,(W,H),interpolation=2);a*=.5
    return o/o.std()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def tache(cx,cy,rx,ry,s,f=.16): return 1-np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2)+f*br(256,s)*.55
T=np.maximum.reduce([tache(960,Y(6)+15,330,235,1),tache(1330,Y(7)+90,215,190,2)-.02,tache(1610,Y(9)+60,120,105,4),tache(330,Y(9)+240,95,80,6),tache(1700,Y(1)+10,70,62,8)])
mou=1/(1+np.exp(np.clip(-T/.02,-50,50)));mou=np.clip(mou,0,1)            # zone mouillée, bord net
# encre délavée : densité optique diffusée dans la zone, coulée vers le bas
d=-np.log(np.clip(enc,.02,1));lav=np.zeros_like(d)
for s,w in((9,.34),(26,.36),(60,.42)): lav+=w*cv2.GaussianBlur(d*mou[...,None],(0,0),s)
k=np.zeros((121,1),np.float32);k[60:]=np.exp(-np.arange(61)/26.)[:,None];lav=.55*lav+.45*cv2.filter2D(lav,-1,k/k.sum())*1.2
cha=br(64,11);dx=(cha*7).astype(np.float32);d2=cv2.remap(d,xx+dx*mou,yy+(br(64,12)*6).astype(np.float32)*mou,1)
prof=np.clip(T/.42,0,1)[...,None]                        # au centre, il ne reste presque rien du trait
D2=d*(1-mou[...,None])+mou[...,None]*(cv2.GaussianBlur(d2,(0,0),3.2)*(.50-.40*prof)+lav*1.55*np.float32([1.0,.95,.90]))
bord=np.exp(-((T-.018)/.022)**2)*(.6+.4*np.clip(br(64,21),-1,1));bord2=np.exp(-((T-.16)/.02)**2)*.35
aur=(bord+bord2)[...,None]*np.float32([.21,.13,.10])*.8+aur0 if False else (bord+bord2)[...,None]*np.float32([.20,.125,.095])
grid=-np.log(np.clip(pap,.02,1));base=grid.min((0,1));gr=(grid-base)
gr=gr*(1-mou[...,None]*.55)
O=np.exp(-(base+gr+D2+aur+mou[...,None]*np.float32([.055,.035,.03])))
fib=br(4,30)*.006+br(256,31)*.007;O=np.clip(O*(1+fib[...,None]),0,1)
cv2.imwrite('page.png',(O*255+.5).astype(np.uint8))
h=cv2.GaussianBlur(mou,(0,0),60)*(cv2.GaussianBlur(br(256,41),(0,0),26)*.95)+br(256,43)*.10*0+.12*cv2.GaussianBlur(br(256,44),(0,0),60)
np.save('h.npy',cv2.resize(h,(374,484),interpolation=3));cv2.imwrite('page_s.jpg',cv2.resize((O*255).astype(np.uint8),(935,1210),interpolation=3))
