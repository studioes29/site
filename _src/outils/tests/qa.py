import asyncio, glob, os, json, sys
from playwright.async_api import async_playwright
os.chdir('/home/claude/site')
ps=[p for p in glob.glob('**/index.html',recursive=True) if not p.startswith(('_src','node_modules'))]
RED={'/'+os.path.dirname(p)+'/' if os.path.dirname(p) else '/' for p in ps if (lambda t:'location.replace' in t or 'http-equiv="refresh"' in t)(open(p).read()[:3000])}
pages=sorted({'/'+os.path.dirname(p)+'/' if os.path.dirname(p) else '/' for p in ps} - RED)
JS=r"""(red)=>{const W=innerWidth,o={};
o.over=document.documentElement.scrollWidth-W;
// liens internes vers des redirections ou des ancres absentes
o.liens=[];document.querySelectorAll('a[href]').forEach(a=>{const h=a.getAttribute('href');if(!h||/^(https?:|mailto:|tel:|javascript:)/.test(h)&&!h.startsWith(location.origin))return;let u;try{u=new URL(h,location.href)}catch(e){return}if(u.origin!==location.origin)return;let p=u.pathname;if(!p.endsWith('/')&&!/\.[a-z0-9]+$/i.test(p))p+='/';if(red.includes(p))o.liens.push('redir:'+h);if(u.hash&&u.pathname===location.pathname&&u.hash.length>1&&!document.getElementById(decodeURIComponent(u.hash.slice(1))))o.liens.push('ancre:'+h)});
// images cassées
o.img=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')&&!i.closest('[hidden]')).map(i=>i.getAttribute('src'));
// boutons et liens collés au bord (mobile)
o.bord=[];if(W<500)document.querySelectorAll('main a.bt, main button.bt, main .vt').forEach(b=>{if(b.hidden||b.closest('.rail,.grp,.cz-c,[hidden],.ae-e:not(.on)'))return;const r=b.getBoundingClientRect();if(r.width&&(r.left<16||r.right>W-16))o.bord.push((b.textContent||'').trim().slice(0,30)+'@'+Math.round(r.left)+'/'+Math.round(r.right))});
// titres qui débordent
o.titre=[];document.querySelectorAll('main h1, main h2, main h3').forEach(h=>{const r=h.getBoundingClientRect();if(!r.width)return;if(h.scrollWidth>h.clientWidth+2&&getComputedStyle(h).overflow!=='hidden')o.titre.push(h.textContent.trim().slice(0,40));if(r.right>W+1&&!h.closest('.rail,.grp,.cz-c,.fg,[aria-hidden=true]'))o.titre.push('hors-écran:'+h.textContent.trim().slice(0,40))});
// rangées : défilables si plus larges que l'écran
o.rail=[];document.querySelectorAll('main .rail, main .grp, main .cz-c').forEach(r=>{const s=getComputedStyle(r);if(r.scrollWidth>r.clientWidth+4&&!/(auto|scroll)/.test(s.overflowX)&&!r.classList.contains('sx-tout'))o.rail.push(r.className);if(r.clientWidth>W+2)o.rail.push('trop large:'+r.className+' '+r.clientWidth)});
// cibles tactiles trop petites
o.petit=[];if(W<500)document.querySelectorAll('main a, main button, main input, main summary').forEach(b=>{const r=b.getBoundingClientRect();if(!r.width||b.closest('[hidden],.ae-e:not(.on)')||getComputedStyle(b).visibility==='hidden')return;if(b.closest('p,li')&&b.tagName==='A'&&!b.classList.contains('bt'))return;if(b.tagName==='INPUT'){const l=b.closest('label')||(b.id&&document.querySelector('label[for="'+b.id+'"]'));if(l){const q=l.getBoundingClientRect();if(q.width>=32&&q.height>=32)return}}if(r.height<32||r.width<32)o.petit.push((b.textContent||b.getAttribute('aria-label')||b.tagName).trim().slice(0,24)+' '+Math.round(r.width)+'x'+Math.round(r.height))});
// images étirées
o.etire=[];document.querySelectorAll('main img').forEach(i=>{const r=i.getBoundingClientRect();if(!i.naturalWidth||r.width<40||r.height<40)return;const c=getComputedStyle(i);if(c.objectFit!=='fill')return;if(i.closest('.obj,.fl-m'))return;const a=i.naturalWidth/i.naturalHeight,b=i.offsetWidth/i.offsetHeight;/* boîte de mise en page : une image pivotée n'est pas étirée */if(Math.abs(a/b-1)>.04)o.etire.push(i.getAttribute('src').slice(-40))});
// textes vides de lien/bouton
o.vide=[...document.querySelectorAll('main a, main button')].filter(b=>!b.closest('[hidden]')&&!(b.textContent.trim()||b.getAttribute('aria-label')||b.querySelector('img[alt]:not([alt=""])')||b.title)).length;
return o}"""
async def m():
  out={}
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      ctx=await b.new_context(viewport=vp,is_mobile=mob,has_touch=mob)
      errs=[];fails=[]
      await ctx.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
      for u in pages:
        errs.clear();fails.clear()
        pg=await ctx.new_page()
        pg.on('pageerror',lambda e: errs.append(str(e)[:120]))
        pg.on('console',lambda m: errs.append('console:'+m.text[:120]) if m.type=='error' else None)
        pg.on('response',lambda r: fails.append(str(r.status)+' '+r.url.replace('http://localhost:8772',''))if r.status>=400 and 'localhost' in r.url else None)
        try:
          await pg.goto('http://localhost:8772'+u, timeout=25000,wait_until='load')
          await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(500)
          await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(500)
          r=await pg.evaluate(JS,sorted(RED))
          r['err']=[e for e in errs if 'net::ERR_FAILED' not in e and 'ERR_BLOCKED' not in e and 'Failed to load resource' not in e]
          r['404']=list(fails)
          r={k:v for k,v in r.items() if v and not (k=='over' and v<=1)}
          if r: print(nom,u,json.dumps(r,ensure_ascii=False)[:900],flush=True)
        except Exception as e: print('err',nom,u,str(e)[:100],flush=True)
        await pg.close()
      await ctx.close()
    await b.close()
  print('FIN',len(pages),'pages')
asyncio.run(m())
