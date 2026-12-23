import math
from playwright.sync_api import sync_playwright as P
T=open('post.html').read()
def pol(n,r1,r2,rot=0): return ' '.join(f'{100+(r1 if i%2==0 else r2)*math.sin(math.pi*i/n+rot):.1f},{100-(r1 if i%2==0 else r2)*math.cos(math.pi*i/n+rot):.1f}' for i in range(2*n))
SO=lambda c,rot=.1:f'<polygon points="{pol(16,100,76,rot)}" fill="{c}"/>'
ET=lambda c:f'<polygon points="{pol(9,100,48,.2)}" fill="{c}"/>'
FL=lambda c:''.join(f'<circle cx="{100+52*math.sin(a*math.pi/3.5):.1f}" cy="{100-52*math.cos(a*math.pi/3.5):.1f}" r="46" fill="{c}"/>' for a in range(7))+f'<circle cx="100" cy="100" r="60" fill="{c}"/>'
E5=lambda c:f'<polygon points="{pol(5,100,40,.12)}" fill="{c}"/>'
L=[('sayo',['Sayo','& le collectif','Mangrove'],'→ VEN 6 NOV<br>20H30','i-004.jpg','50% 40%','#BFDAF7',ET('#FF6A54'),(850,900,270),150),
('keza',['Kéza'],'→ SAM 14 NOV<br>20H30','i-005.jpg','50% 20%','#C8EBD7',FL('#4A52E0'),(860,960,250),250),
('louve',['Louve','Majeure'],'→ VEN 9 OCT<br>20H30','i-002.jpg','50% 62%','#CAC2F3',SO('#FFE45C'),(880,950,260),218),
('noemie',['Noémie','Karval'],'→ SAM 17 OCT<br>20H30','i-003.jpg','22% 50%','#FFD3AE',FL('#F8C6D2'),(870,930,270),218),
('velodrome',['Vélodrome'],'→ VEN 22 JAN<br>20H30','i-010.jpg','50% 45%','#F8C6D2',E5('#FFE45C'),(900,770,230),218)]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1200,'height':1697})
    for n,t,d,f,pos,c,s,(x,y,k),fs in L:
        h=T.replace('<body></body>',f'<body style="--c:{c};background:{c}"><div class=ph style="background-image:url({f});background-position:{pos}"></div><svg viewBox="0 0 200 200" style="left:{x}px;top:{y}px;width:{k}px">{s}</svg><h1 style="font-size:{fs}px">{"".join(f"<span{' class=ac' if any(z in i for z in 'éÉ') else ''}>{i}</span>" for i in t)}</h1><p>{d.replace('→','<svg viewBox="0 0 60 40" style="position:static;width:.86em;height:.6em;margin-right:.18em"><path d="M0 20H54M36 3L54 20L36 37" fill="none" stroke="#141210" stroke-width="8"/></svg>')}</p><img src=logo.png></body>')
        open('p_.html','w').write(h);g.goto('file:///home/claude/w/sw/p_.html');g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/w/pr/sou/aff_{n}.jpg',type='jpeg',quality=95)
