# Usage : python3 _src/outils/tel_accueil.py <racine du dépôt>
# Rend le téléphone de l'accueil (rubrique Fill) : châssis titane, bord noir fin, îlot, barre d'état ; fond transparent
import base64,sys
from playwright.sync_api import sync_playwright
from PIL import Image
S=sys.argv[1]
im=Image.open(S+'/accueil/f_mobile.webp').convert('RGB')
W,H=im.size
b=46 # place de la barre d'état, prolongée avec le papier du haut de la capture
o=Image.new('RGB',(W,H)); o.paste(im.crop((0,0,W,b//2)).transpose(Image.FLIP_TOP_BOTTOM),(0,b//2)); o.paste(im.crop((0,0,W,b//2)),(0,0)); o.paste(im.crop((0,0,W,518)),(0,b)); o.paste(im.crop((0,518+b,W,H)),(0,518+b)); o.save('/tmp/ecran.png')  # la place est reprise sur le vide sous les boutons
u='data:image/png;base64,'+base64.b64encode(open('/tmp/ecran.png','rb').read()).decode()
h=f'''<body style="margin:0;background:transparent"><style>*{{box-sizing:border-box}}
.t{{position:absolute;left:10px;top:10px;width:480px;height:1018px;border-radius:78px;background:linear-gradient(100deg,#8d8983,#d9d5ce 3%,#a5a19a 7%,#77736d 50%,#99958e 93%,#d3cfc8 97%,#6f6b66);box-shadow:inset 0 0 0 1px rgba(40,36,32,.55),inset 0 2px 2px rgba(255,255,255,.7),inset 0 -2px 2px rgba(0,0,0,.4)}}
.n{{position:absolute;inset:5px;border-radius:73px;background:#050505;box-shadow:inset 0 0 0 1px #2c2a29,inset 0 0 4px 1px rgba(255,255,255,.12)}}
.e{{position:absolute;inset:14px;border-radius:64px;overflow:hidden;background:#f1efea}}.e img{{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover;object-position:top}}
.i{{position:absolute;left:50%;top:15px;width:132px;height:37px;margin-left:-66px;border-radius:19px;background:#000}}.i:after{{content:"";position:absolute;right:11px;top:11px;width:15px;height:15px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#2b3a63,#0c1020 55%,#050505)}}
.h{{position:absolute;left:58px;top:20px;font:650 21px/27px "Inter Tight";color:#141414}}
.s{{position:absolute;right:42px;top:26px}}
.b{{position:absolute;background:linear-gradient(90deg,#5f5b56,#b9b5ae 45%,#77736d);border-radius:3px;width:7px}}
.a{{position:absolute;left:14px;top:14px;right:14px;bottom:14px;border-radius:64px;background:linear-gradient(112deg,rgba(255,255,255,.20),rgba(255,255,255,.05) 24%,transparent 24.4%)}}</style>
<style>@font-face{{font-family:"Inter Tight";font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(S+'/f/it.woff2','rb').read()).decode()})}}</style>
<i class=b style="left:6px;top:180px;height:34px"></i><i class=b style="left:6px;top:252px;height:66px"></i><i class=b style="left:6px;top:334px;height:66px"></i><i class=b style="left:487px;top:284px;height:106px"></i>
<div class=t><div class=n></div><div class=e><img src="{u}"><span class=h>9:41</span><svg class=s width="72" height="17" viewBox="0 0 66 14" fill="#141414"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="6" width="3" height="7" rx="1"/><rect x="10" y="3" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="13" rx="1"/><rect x="36" y="1" width="24" height="12" rx="4"/><rect x="61.5" y="5" width="2" height="4" rx="1"/></svg><div class=i></div></div><div class=a></div></div>'''
with sync_playwright() as p:
    x=p.chromium.launch(); y=x.new_page(viewport={'width':500,'height':1038},device_scale_factor=1.4); y.set_content(h); y.wait_for_timeout(500); y.screenshot(path='/tmp/tel.png',omit_background=True); x.close()
Image.open('/tmp/tel.png').save(S+'/accueil/f_tel.webp','WEBP',quality=90,method=6)
