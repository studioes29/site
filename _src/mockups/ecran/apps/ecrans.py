"""écrans nets (x3) des deux applications, pour les rendus et les livrables"""
from playwright.sync_api import sync_playwright as P
import os,runpy
O='/home/claude/w/app/e/';os.makedirs(O,exist_ok=True);A='file:///home/claude/w/app/'
L={'lock':'lock+2','home':'home+1','msg':'msg+1.6','cli':'cli+3.4','dev':'dev+3.6','arg':'arg+2.4','vei':'vei+.6','seul':'seul+2.5'}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3)
    for v in('tableau','budget','inverse','objectifs','semaine','trans'): g.goto('about:blank');g.goto(A+'flouz/index.html#'+v);g.wait_for_timeout(2300);g.screenshot(path=O+f'flz_{v}.png')
    g.click('#plus');g.wait_for_timeout(900)
    for k in('1','2',',','5','0'): g.click(f'#clav b[data-t="{k}"]')
    g.wait_for_timeout(500);g.screenshot(path=O+'flz_saisie.png')
    g.goto(A+'pli/app.html');g.wait_for_timeout(500);g.add_style_tag(content='#tc{display:none}')
    for k,e in L.items(): g.evaluate(f'FR(DEB.{e})');g.screenshot(path=O+f'pli_{k}.png')
    D=runpy.run_path('/home/claude/w/app/pli/desk.py');g=b.new_page(viewport={'width':1184,'height':740},device_scale_factor=2);g.goto(A+'pli/app.html');g.add_style_tag(content=D['CSS']);g.wait_for_timeout(300)
    for v in('auj','cli','arg','vei'): g.evaluate(D['JS'],v);g.wait_for_timeout(120);g.screenshot(path=O+f'pli_d_{v}.png')
