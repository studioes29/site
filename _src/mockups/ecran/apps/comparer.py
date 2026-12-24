from playwright.sync_api import sync_playwright as P
import cv2
O='/home/claude/site/projets/flouz/img/'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1260/390)
    for v,y in(('objectifs',62),('semaine',106)):
        g.goto('about:blank');g.goto('file:///home/claude/w/app/flouz/index.html#'+v);g.wait_for_timeout(2300);g.add_style_tag(content='.tab{display:none!important}'+('[data-v=objectifs]{zoom:1.06}.obj:nth-of-type(n+2){display:none}#vers-sem{display:none!important}' if v=='objectifs' else '#top{display:none}'));g.screenshot(path='_c.png',clip=dict(x=0,y=y,width=390,height=488));a=cv2.imread('_c.png')[:1575,:1260];cv2.imwrite(O+f'tel-{v}.webp',a,[64,92]);cv2.imwrite(O+f'tel-{v}-900.webp',cv2.resize(a,(900,1125),interpolation=3),[64,90]);print(a.shape)
a=cv2.imread('/home/claude/site/projets/plateforme-interne/img/m-devis.webp');cv2.imwrite('/tmp/q1.png',cv2.resize(a,None,fx=.5,fy=.5))
