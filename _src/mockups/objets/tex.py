import re
from playwright.sync_api import sync_playwright as P
s=open('/home/claude/site/_src/accueil.html',encoding='utf8').read();sv=re.search(r'<svg viewBox="102 58 96 184".*?</svg>',s,re.S).group(0).replace('class="ct"','fill="none" stroke="#F3ECDF" stroke-width="1.6"').replace('class="mg"','fill="#F3ECDF"')
F='''<style>@font-face{font-family:B;src:url(/f/br.woff2);font-weight:200 800}@font-face{font-family:U;src:url(/f/ur-i.woff2);font-weight:100 900;font-style:italic}@font-face{font-family:I;src:url(/f/it.woff2);font-weight:100 900}*{box-sizing:border-box;margin:0}body{background:#fff}</style>'''
L=[('Festival, reportage photo','deux journées','1 100,00 €'),('Livraison le soir même','sélection pour vos réseaux','150,00 €'),('Droits d’utilisation','communication du festival','inclus')]
D=F+'<div id="d" style="width:1050px;height:1485px;background:#FBF9F4;color:#171717;padding:96px 90px;font:400 25px/1.45 I;letter-spacing:-.01em;position:relative"><div style="display:flex;justify-content:space-between;align-items:flex-start"><div style="font:800 112px/.9 B;letter-spacing:-.055em">Devis</div><div style="width:46px">'+sv.replace('#F3ECDF','#171717')+'</div></div><div style="margin-top:14px;font:italic 300 40px/1.1 I">Festival, juillet 2027</div><div style="margin-top:120px;border-top:2px solid #171717">'+''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:30px 0;border-bottom:1.5px solid #17171733"><div><b style="font:700 32px/1.2 B;letter-spacing:-.03em">{a}</b><div style="opacity:.6">{b}</div></div><b style="font:700 32px/1.2 B;letter-spacing:-.03em;white-space:nowrap">{c}</b></div>' for a,b,c in L)+'</div><div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:64px"><span style="font-size:28px">Total</span><b style="font:800 96px/1 B;letter-spacing:-.055em">1 250 €</b></div><div style="position:absolute;left:90px;bottom:90px;opacity:.6">Studio ES<br>studioes.fr</div></div>'
# carte de visite, 85 x 55 mm, 20 px par mm : deux cartons contrecollés, celui du dessus est entaillé d'une encoche qui découvre le logo sur celui du dessous
def carte(fond,encre,c): return F+f'<div id="d" style="width:1700px;height:1100px;background:{fond};color:{encre};position:relative;letter-spacing:-.015em">{c}</div>'
NO,BE='#151414','#F3ECDF'
lg=lambda c,x:f'<div style="position:absolute;{x}:96px;top:84px;width:158px">'+sv.replace('#F3ECDF',c)+'</div>'
AV=carte(NO,BE,'<div style="position:absolute;left:96px;bottom:84px;font:500 62px/1.4 I"><b style="display:block;font:800 268px/.86 B;letter-spacing:-.06em;margin:0 0 64px -5px">Studio ES</b>contact@studioes.fr<br>06 51 22 21 07</div>')
AVD=carte(BE,NO,lg(NO,'right'))
AR=carte(BE,NO,'<div style="position:absolute;left:96px;bottom:84px;font:800 176px/.93 B;letter-spacing:-.055em;margin-left:-4px">Photographie,<br>saisons,<br>sites et outils</div>')
ARD=carte(NO,BE,lg(BE,'right'))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1300,'height':1500})
    for n,h in(('devis',D),('avant',AV),('avant_d',AVD),('arriere',AR),('arriere_d',ARD)): g.goto('http://localhost:8772/robots.txt');g.set_content('<base href="http://localhost:8772/">'+h);g.wait_for_timeout(600);g.locator('#d').screenshot(path=f't/{n}.png')
