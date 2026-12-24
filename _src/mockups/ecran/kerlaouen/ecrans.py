from playwright.sync_api import sync_playwright as P
import cv2,numpy as np
O='/home/claude/w/app/e/';U='file:///home/claude/w/app/ker/app.html'
def c(g,s,i=0): g.locator(s).nth(i).click();g.wait_for_timeout(600)
def E(g,n): g.wait_for_timeout(500);g.screenshot(path=O+f'ker_{n}.png')
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);
    def pg(): g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3);g.goto(U);g.wait_for_timeout(700);return g
    g=pg();E(g,'accueil')
    c(g,'[data-k="12"]');c(g,'[data-a=famille]',1);c(g,'[data-k="48"]');c(g,'[data-a=famille]',2);c(g,'[data-k="88"]');E(g,'choix');c(g,'[data-a=nom][data-v="Gaëlle Riou"]');E(g,'prete');g.evaluate('scrollTo(0,0)');E(g,'prete2')
    g=pg();c(g,'[data-k="nav-rev"]');E(g,'revision')
    g=pg();c(g,'[data-k="nav-cher"]');E(g,'adherents');g.fill('#q','42');E(g,'quarante');g.fill('#q','gilet M');E(g,'gilets')
    g=pg();c(g,'[data-k="42"]');E(g,'rend')
    g=pg()
    for i in range(3): c(g,'.gens');g.wait_for_timeout(500);c(g,'.tout')
    E(g,'rentre')
I=[cv2.resize(cv2.imread(O+f'ker_{n}.png'),(292,633),interpolation=3) for n in('accueil','choix','prete','prete2','revision','adherents','quarante','gilets','rend','rentre')]
cv2.imwrite('/tmp/ker.png',np.vstack([np.hstack(I[:5]),np.hstack(I[5:])]))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3);g.goto(U);g.wait_for_timeout(700)
    c(g,'[data-a=famille]',1);E(g,'combi')
