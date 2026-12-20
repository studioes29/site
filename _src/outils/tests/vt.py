import asyncio, glob, os
from playwright.async_api import async_playwright
os.chdir('/home/claude/site')
import sys
pages=sys.argv[1:] or ['/']+sorted({'/'+os.path.dirname(p)+'/' for p in glob.glob('**/index.html',recursive=True) if not p.startswith(('_src','node_modules')) and p!='index.html'})
JS="""(()=>{const o=[];document.querySelectorAll('.vt').forEach(b=>{if(b.hidden)return;const r=b.previousElementSibling;const c=r&&r.firstElementChild;const t=b.closest('section')&&b.closest('section').querySelector('h2');const bl=b.getBoundingClientRect().left;o.push([Math.round(bl),c?Math.round(c.getBoundingClientRect().left+(r.scrollLeft||0)):null,t?Math.round(t.getBoundingClientRect().left):null,r?r.className:''])});return o})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      pg=await b.new_page(viewport=vp,is_mobile=mob,has_touch=mob)
      for u in pages:
        try:
          await pg.goto('http://localhost:8772'+u, timeout=20000); await pg.wait_for_timeout(800)
          r=await pg.evaluate(JS)
          bad=[x for x in r if x[2] is not None and abs(x[0]-x[2])>3]
          if bad: print(nom,u,bad)
        except Exception as e: print('err',u,str(e)[:80])
    await b.close()
asyncio.run(m())
