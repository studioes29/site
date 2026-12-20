import asyncio, glob, os
from playwright.async_api import async_playwright
os.chdir('/home/claude/site')
pages=['/']+sorted({'/'+os.path.dirname(p)+'/' for p in glob.glob('**/index.html',recursive=True) if not p.startswith(('_src','node_modules')) and p!='index.html'})
JS="""(()=>{const out=[];document.querySelectorAll('img').forEach(i=>{const r=i.getBoundingClientRect();if(!i.naturalWidth||r.width<40||r.height<40)return;const c=getComputedStyle(i);if(c.objectFit!=='fill'&&c.objectFit!=='')return;const a=i.naturalWidth/i.naturalHeight,b=r.width/r.height;if(Math.abs(a/b-1)>.04)out.push([i.getAttribute('src').slice(-48),Math.round(a*100)/100,Math.round(b*100)/100,(i.closest('[class]')||{}).className])});return out})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      pg=await b.new_page(viewport=vp,is_mobile=mob,has_touch=mob)
      await pg.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
      for u in pages:
        try:
          await pg.goto('http://localhost:8772'+u, timeout=20000); await pg.wait_for_timeout(300)
          await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
          await pg.wait_for_timeout(900)
          r=await pg.evaluate(JS)
          if r: print(nom,u,r[:6])
        except Exception as e: print('err',u,str(e)[:80])
    await b.close()
asyncio.run(m())
