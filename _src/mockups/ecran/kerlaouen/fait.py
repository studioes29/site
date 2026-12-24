import re
h=open('/home/claude/w/sp/club.html',encoding='utf8').read()
N={'Alix Exemple':'Alix Morvan','Erwan Témoin':'Erwan Kerbrat','Gaëlle Fictif':'Gaëlle Riou','Jeanne Modèle':'Jeanne Le Goff','Malo Dessai':'Malo Tanguy','Nolwenn Factice':'Nolwenn Abgrall','Soizic Brouillon':'Soizic Cadiou','Titouan Maquette':'Titouan Guéguen'}
for a,b in N.items(): assert a in h;h=h.replace(a,b)
h=h.replace('env(safe-area-inset-top)','var(--ht)').replace('env(safe-area-inset-bottom)','var(--bs)')
BAT='<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".6" y=".6" width="22.8" height="11.8" rx="3.6" fill="none" stroke="currentColor" stroke-opacity=".4" stroke-width="1.1"/><path d="M25 4.4v4.2c.9-.3 1.5-1.2 1.5-2.1S25.900 4.700 25 4.400z" fill="currentColor" fill-opacity=".45"/><rect x="2.200" y="2.200" width="16.500" height="8.600" rx="2.200" fill="currentColor"/></svg>'
SIG='<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect y="8" width="3" height="4" rx=".8"/><rect x="5" y="5.500" width="3" height="6.500" rx=".8"/><rect x="10" y="3" width="3" height="9" rx=".8"/><rect x="15" width="3" height="12" rx=".8"/></svg>'
WI='<svg width="17" height="12" viewBox="0 0 17 12" fill="none" stroke="currentColor" stroke-width="1.900" stroke-linecap="round"><path d="M1.200 4.300a10.500 10.500 0 0 1 14.600 0M3.900 7.200a6.600 6.600 0 0 1 9.200 0"/><circle cx="8.500" cy="10.200" r=".9" fill="currentColor" stroke-width="1"/></svg>'
st='''<style>:root{--ht:52px;--bs:20px}html,body{height:auto}body{width:390px!important;max-width:390px!important;margin:0!important}
#st{position:fixed;left:0;top:0;width:390px;height:54px;z-index:9;pointer-events:none;color:var(--encre);font:650 17px/1 "SF Pro Text",Inter,Archivo,sans-serif;letter-spacing:-.01em}
#st b{position:absolute;left:50px;top:21px;font-weight:650}#st span{position:absolute;right:30px;top:22px;display:flex;gap:6px;align-items:center}#st i{position:absolute;left:133px;top:11px;width:124px;height:36px;border-radius:18px;background:#000}
.rev:not(.ajour) #st{color:#fff}#ind{position:fixed;left:127px;bottom:8px;width:136px;height:5px;border-radius:3px;background:var(--encre);z-index:9;pointer-events:none}
footer{display:none!important}::-webkit-scrollbar{display:none}</style>'''
bar=f'<div id="st"><b>10:30</b><i></i><span>{SIG}{WI}{BAT}</span></div><div id="ind"></div>'
hor='''<script>(()=>{const B=Date,O=new B(2026,6,8,10,30,20)-B.now();window.Date=class extends B{constructor(...a){a.length?super(...a):super(B.now()+O)}static now(){return B.now()+O}};
const S=window.scrollTo.bind(window);const va=(y,d)=>{const y0=scrollY,m=document.documentElement.scrollHeight-innerHeight;y=Math.max(0,Math.min(m,y));if(!d)return S(0,y);let t0=null;const f=t=>{t0??=t;const k=Math.min(1,(t-t0)/420);S(0,y0+(y-y0)*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
window.scrollBy=(a,b)=>typeof a==='object'?va(scrollY+a.top,a.behavior==='smooth'):va(scrollY+b,0);window.scrollTo=(a,b)=>typeof a==='object'?va(a.top,a.behavior==='smooth'):va(b,0)})()</script>'''
i=h.index('</head>');h=h[:i]+st+hor+h[i:];i=h.index('<header>');h=h[:i]+bar+h[i:]
open('app.html','w',encoding='utf8').write(h)
