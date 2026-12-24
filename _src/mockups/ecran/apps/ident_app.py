"""signes d'identité de flouz et de Pli : cinq tuiles chacun, dessinées en HTML et exportées nettes"""
import sys,cv2,numpy as np
from playwright.sync_api import sync_playwright as P
S='/home/claude/site/projets/'
FL='''<style>@font-face{font-family:Ra;src:url(flouz/f/ra.woff2);font-weight:100 900}@font-face{font-family:N;src:url(flouz/f/nu.woff2);font-weight:200 1000}
*{box-sizing:border-box;margin:0}body{margin:0;width:max-content}.t{position:relative;overflow:hidden;width:800px;height:750px}.L{width:1640px}
.lo{font:800 1em/1 Ra;color:#fff;white-space:nowrap;display:flex;align-items:baseline}.lo s{text-decoration:none;margin-left:-.022em}.lo i{width:.168em;height:.168em;background:#F6C330;margin-left:.115em}
.n{font-family:N}</style>'''
LO='<div class="lo" style="font-size:%dpx"><s style="margin:0">fl</s><s>o</s><s>u</s><s>z</s><i></i></div>'
I={'home':'<path d="M3 11l9-7 9 7v9H3z"/>','bag':'<path d="M6 7h12l-1 13H7z"/><path d="M9 7a3 3 0 0 1 6 0"/>','cup':'<path d="M4 8h12v5a5 5 0 0 1-10 0z"/><path d="M16 9h2a2 2 0 0 1 0 4h-2"/>','truck':'<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>','wifi':'<path d="M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0M12 19h.01"/>','heart':'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'}
pic=lambda k,c,d=190:f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{c}24;color:{c};display:grid;place-items:center"><svg width="{d*.46}" height="{d*.46}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg></div>'
bar=lambda c,p,n,v:f'<div style="margin-bottom:46px"><div class="n" style="display:flex;justify-content:space-between;font-weight:800;font-size:38px;color:#eef0ff;margin-bottom:16px"><span>{n}</span><span style="color:{c}">{v}</span></div><div style="height:22px;border-radius:12px;background:#ffffff14"><div style="height:100%;border-radius:12px;width:{p}%;background:{c}"></div></div></div>'
flz=[('titre','L',f'<div style="position:absolute;inset:0;background:#4A25B5"></div><div style="position:absolute;left:0;right:0;top:150px;display:flex;justify-content:center">{LO%430}</div>'),
 ('icone','',f'<div style="position:absolute;inset:0;background:#EDEAF6"></div><div style="position:absolute;left:195px;top:105px;width:410px;height:410px;border-radius:94px;background:#20134F;display:grid;place-items:center">{LO%124}</div>'),
 ('pictos','','<div style="position:absolute;inset:0;background:#161830"></div><div style="position:absolute;left:75px;top:95px;display:grid;grid-template-columns:repeat(3,190px);gap:42px 40px">'+''.join(pic(*x) for x in(('home','#5E90FF'),('bag','#22C48A'),('cup','#F39A2C'),('truck','#F6C330'),('wifi','#A57CFF'),('heart','#FF6B81')))+'</div>'),
 ('jauges','','<div style="position:absolute;inset:0;background:#222543"></div><div style="position:absolute;left:75px;right:75px;top:100px">'+bar('#5E90FF',91,'Logement','91 %')+bar('#F6C330',73,'Transport','73 %')+bar('#22C48A',20,'Quotidien','20 %')+'</div>')]
PC='''<style>@font-face{font-family:T;font-weight:100 900;src:url(pli/besley.woff2)}@font-face{font-family:L;font-weight:100 900;src:url(pli/franklin.woff2)}*{box-sizing:border-box;margin:0}body{margin:0;width:max-content}.t{position:relative;overflow:hidden;width:800px;height:750px}.L{width:1640px}</style>'''
def logo(u,A='#E4452A',B='#F8B9C9'):
    q=lambda p,c:f'<path d="M'+'L'.join(f'{x*u:.2f} {y*u:.2f}' for x,y in p)+f'Z" fill="{c}"/>'
    return f'<svg width="{6.8*u}" height="{8*u}" viewBox="0 {-u} {6.8*u} {8*u}" style="display:block">'+q([[0,2],[1,2],[1,7],[0,7]],A)+q([[0,2],[1,1],[2.2,1],[2.2,2]],B)+q([[2.2,1],[3.2,2],[3.2,4],[2.2,4]],A)+q([[3.2,4],[2.2,5],[1,5],[1,4]],B)+q([[4,-1],[5,-1],[5,5],[4,5]],A)+q([[5.8,2.24],[6.8,2.24],[6.8,5],[5.8,5]],A)+q([[5.8,2],[6.8,1],[6.8,2]],B)+'</svg>'
J={'j':'<path d="M4 6.5h16v13.5H4zM4 10.5h16M8 3.5v5M16 3.5v5"/>','c':'<circle cx="9" cy="8" r="3.6"/><path d="M2.5 20c.6-4 3-6 6.5-6s5.9 2 6.5 6M15.5 4.8a3.5 3.5 0 0 1 0 6.5M18 14.5c2 .8 3.2 2.7 3.5 5.5"/>','d':'<path d="M6 3h8.5L19 7.5V21H6zM9.5 12h6M9.5 16h6"/>','a':'<path d="M4 20V11M10 20V5M16 20v-7M21 20H3"/>','v':'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>','m':'<path d="M3 6h18v12.5H3zM3 6.5l9 7 9-7"/>'}
jc=lambda k,on:f'<div style="width:190px;height:190px;display:grid;place-items:center;background:{"#1C2354" if on else "transparent"};color:{"#FBF6EB" if on else "#1C2354"}"><svg width="112" height="112" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">{J[k]}</svg></div>'
rub='<svg width="1050" height="642" viewBox="0 0 350 214" style="position:absolute;left:70px;top:105px"><path d="M0 23H327V95H23V167H350" fill="none" stroke="#1c235420" stroke-width="46" stroke-linejoin="bevel"/><path d="M0 23H327V95H23V167H350" fill="none" stroke="#1C2354" stroke-width="46" stroke-linejoin="bevel" stroke-dasharray="582 3000"/>'+''.join(f'<text x="{x}" y="{y}" fill="{c}" style="font:600 15.5px L;letter-spacing:-.015em">{t}</text>' for x,y,t,c in((16,28.5,'Contact','#fff'),(92,28.5,'Visite','#fff'),(158,28.5,'Devis','#fff'),(158,100.5,'Acompte','#fff'),(54,100.5,'Fabrication','#1C2354')))+'</svg>'
pli=[('titre','L',f'<div style="position:absolute;inset:0;background:#FBF6EB"></div><div style="position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center">{logo(76)}</div>'),
 ('chiffres','','<div style="position:absolute;inset:0;background:#FFCB45;color:#1C2354"></div><div style="position:absolute;left:70px;top:95px;white-space:nowrap;font:700 182px/1.02 T;letter-spacing:-.055em;color:#1C2354">4 330 €<br>signé</div>'.replace('4 330 €','4\u202f330\u202f€')),
 ('pictos','','<div style="position:absolute;inset:0;background:#A9CBE8"></div><div style="position:absolute;left:75px;top:95px;display:grid;grid-template-columns:repeat(3,190px);gap:42px 40px">'+''.join(jc(k,k=='j') for k in 'jcdavm')+'</div>'),
 ('ruban','',f'<div style="position:absolute;inset:0;background:#F1E9D8"></div>{rub}')]
def bandes(o,C): open(o,'w').write('<svg preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" width="800" height="400">'+''.join(f'<rect x="{i*800//len(C)}" width="{800//len(C)+2}" height="400" fill="{c}"/>' for i,c in enumerate(C))+'</svg>')
if __name__=='__main__':
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1700,'height':800},device_scale_factor=1.25)
        for slug,css,T in(('flouz',FL,flz),('plateforme-interne',PC,pli)):
            A=[]
            for n,c,h in T:
                open('_i.html','w',encoding='utf8').write('<meta charset=utf-8>'+css+f'<div class="t {c}">{h}</div>');g.goto('file:///home/claude/w/app/_i.html');g.wait_for_timeout(350);g.locator('.t').screenshot(path='_i.png');a=cv2.imread('_i.png');cv2.imwrite(f'{S}{slug}/img/{n}.webp',a,[64,94]);A.append(cv2.resize(a,(round(a.shape[1]*380/a.shape[0]),380),interpolation=3))
            cv2.imwrite(f'/tmp/i_{slug}.png',np.hstack(A))
    bandes(S+'flouz/img/couleurs.svg',['#161830','#6A46E0','#F6C330','#22C48A']);bandes(S+'plateforme-interne/img/couleurs.svg',['#1C2354','#E4452A','#F8B9C9','#FFCB45','#A9CBE8','#FBF6EB'])
