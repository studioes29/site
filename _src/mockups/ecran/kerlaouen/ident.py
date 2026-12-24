"""signes d'identité et planche d'étiquettes du club de Kerlaouen"""
import sys,cv2,numpy as np,os
from playwright.sync_api import sync_playwright as P
sys.path.insert(0,'..');S='/home/claude/site/projets/kerlaouen/img/';os.makedirs(S,exist_ok=True)
O,E,F,V,B='#FF6B2C','#06262E','#E9F0EE','#8FD3BE','#FFFFFF'
CSS='''<style>@font-face{font-family:A;src:url(archivo.woff2);font-weight:100 900;font-stretch:62% 125%}*{box-sizing:border-box;margin:0}body{margin:0;width:max-content;font-family:A;color:#06262E;-webkit-font-smoothing:antialiased}.t{position:relative;overflow:hidden;width:800px;height:750px}.L{width:1640px}
.x{font-weight:800;font-stretch:125%;letter-spacing:-.025em;line-height:1}.p{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}.p span{font-weight:650}</style>'''
def pc(x,y,w,h,n,s,bg='#fff',c=E,fs=150,ss=44): return f'<div class="p" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};color:{c}"><b class="x" style="font-size:{fs}px">{n}</b><span style="font-size:{ss}px;margin-top:{fs*.16:.0f}px;line-height:1">{s}</span></div>'
T='';SZ='S Nolwenn M L Titouan S M M L XL'.split();w,h,g=290.8,252,24
for i,z in enumerate(SZ): T+=pc(45+i%5*(w+g),45+i//5*(h+g),w,h,41+i,z,O if i in(1,4) else B,fs=124,ss=38)
etat=''.join(pc(75+i*226,0,198,206,*a) for i,a in enumerate(()))
def ligne(y,n,s,bg,c,t): return pc(75,y,152,152,n,s,bg,c,70,23)+f'<b style="position:absolute;left:265px;top:{y}px;height:152px;display:flex;align-items:center;font-weight:750;font-size:58px;letter-spacing:-.02em">{t}</b>'
arev=f'<div class="p" style="left:75px;top:379px;width:152px;height:152px;justify-content:flex-start"><b class="x" style="font-size:70px;margin-top:22px">52</b><span style="position:absolute;left:0;right:0;bottom:0;height:50px;background:{E};color:#fff;font-size:24px;display:grid;place-items:center">À réviser</span></div><b style="position:absolute;left:265px;top:379px;height:152px;display:flex;align-items:center;font-weight:750;font-size:58px;letter-spacing:-.02em">À contrôler</b>'
SG=[('grille','L',f'<div style="position:absolute;inset:0;background:{F}"></div>{T}'),
 ('compteur','',f'<div style="position:absolute;inset:0 0 50% 0;background:{O}"></div><div style="position:absolute;inset:50% 0 0 0;background:{V}"></div><div class="x" style="position:absolute;left:70px;top:0;height:375px;display:flex;align-items:center;font-size:138px;white-space:nowrap">6 sortis</div><div class="x" style="position:absolute;left:70px;top:375px;height:235px;display:flex;align-items:center;font-size:70px;white-space:nowrap">Tout est rentré</div>'),
 ('etats','',f'<div style="position:absolute;inset:0;background:{F}"></div>'+ligne(45,43,'M',B,E,'À la base')+ligne(212,42,'Nolwenn',O,E,'En mer')+arev),
 ('numero','',f'<div style="position:absolute;inset:0;background:{E}"></div><div class="x" style="position:absolute;left:0;right:0;top:112px;text-align:center;font-size:440px;color:#fff;letter-spacing:-.045em">42</div>')]
def etiq(C,L,d,n0,W,H):
    m=70;g=26;top=170;w=(W-2*m-(C-1)*g)/C;h=(H-top-m-(L-1)*g)/L
    return f'<div class="t" style="width:{W}px;height:{H}px;background:#F6F8F6"><div style="position:absolute;left:{m}px;right:{m}px;top:66px;display:flex;justify-content:space-between;align-items:baseline;font-size:38px;font-weight:650"><b class="x" style="font-size:56px">{d}</b><span>Club nautique de Kerlaouen</span></div>'+''.join(f'<div style="position:absolute;left:{m+(i%C)*(w+g):.1f}px;top:{top+(i//C)*(h+g):.1f}px;width:{w:.1f}px;height:{h:.1f}px;background:{E};color:#fff;display:grid;place-items:center;border-radius:14px"><b class="x" style="font-size:{min(w*.50,h*.6):.0f}px">{n0+i}</b></div>' for i in range(C*L))+'</div>'
if __name__=='__main__':
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1700,'height':2200},device_scale_factor=1.25);A=[]
        def pose(h,o): open('_i.html','w',encoding='utf8').write('<meta charset=utf-8>'+CSS+h);g.goto('file:///home/claude/w/app/ker/_i.html');g.wait_for_timeout(350);g.locator('.t').screenshot(path=o);return cv2.imread(o)
        for n,c,h in SG: a=pose(f'<div class="t {c}">{h}</div>','_i.png');cv2.imwrite(S+n+'.webp',a,[64,94]);A.append(cv2.resize(a,(round(a.shape[1]*380/a.shape[0]),380),interpolation=3))
        E1=pose(etiq(4,5,'Combinaisons, 41 à 60','41' and 41,1500,2121),'/home/claude/w/app/e/ker_etiq.png');E2=pose(etiq(5,3,'Combinaisons, 41 à 55',41,1680,1050),'/home/claude/w/app/e/ker_etiq_m.png')
        cv2.imwrite('/tmp/ki.png',np.hstack(A));cv2.imwrite('/tmp/ke.png',np.hstack([cv2.resize(E1,(495,700),interpolation=3),cv2.resize(E2,(1120,700),interpolation=3)]))
    from ident_app import bandes;bandes(S+'couleurs.svg',[E,O,V,F,B])
