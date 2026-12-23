import sys
from playwright.sync_api import sync_playwright as P
# python3 cap.py <url> <adresse affichée> <sortie> <teinte barre> [y]
u,adr,out,teinte=sys.argv[1:5];y=int(sys.argv[5]) if len(sys.argv)>5 else 0
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1520,'height':898},device_scale_factor=2);g.goto(u);g.wait_for_timeout(2500)
    for t in('Refuser','Tout refuser','Continuer sans accepter'):
        k=g.get_by_role('button',name=t)
        if k.count() and k.first.is_visible(): k.first.click();g.wait_for_timeout(600);break
    g.add_style_tag(content='body{margin:0!important}');g.evaluate('y=>scrollTo(0,y)',y);g.wait_for_timeout(1500);g.screenshot(path='_c.png')
    h=b.new_page(viewport={'width':1520,'height':52},device_scale_factor=2)
    h.set_content(f'''<style>body{{margin:0;height:52px;background:{teinte};font:500 13.5px "Inter Tight",Inter,Helvetica,Arial;color:#fffc;display:flex;align-items:center;position:relative}}i{{width:11px;height:11px;border-radius:9px;background:#fff3;margin-left:9px}}i:first-child{{margin-left:20px}}p{{position:absolute;left:50%;transform:translateX(-50%);margin:0;background:#ffffff14;border-radius:9px;padding:0;width:430px;height:30px;line-height:30px;text-align:center}}svg{{position:absolute;top:18px;stroke:#fff9;fill:none;stroke-width:1.7}}</style><i></i><i></i><i></i>
<svg style="left:112px" width="16" height="16"><path d="M10 3 5 8l5 5"/></svg><svg style="left:140px;opacity:.45" width="16" height="16"><path d="M6 3l5 5-5 5"/></svg><p>{adr}</p><svg style="right:24px" width="16" height="16"><path d="M8 3v10M3 8h10"/></svg>''');h.screenshot(path='_b.png');import shutil;shutil.copy('_b.png',out.replace('.png','_barre.png'))
import cv2,numpy as np
a,b=cv2.imread('_b.png'),cv2.imread('_c.png');cv2.imwrite(out,np.vstack([a,b]));print(np.vstack([a,b]).shape)
