import asyncio,sys,collections
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1440,'height':900})
    await pg.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
    for u in sys.argv[1:]:
      await pg.goto('http://localhost:8772'+u); await pg.wait_for_timeout(1200)
      seen=[];bad=collections.Counter();hid=collections.Counter()
      for i in range(120):
        await pg.keyboard.press('Tab'); await pg.wait_for_timeout(25)
        r=await pg.evaluate("""(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const s=getComputedStyle(e),r=e.getBoundingClientRect();
          const vis=(s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0)||s.boxShadow!=='none';
          const lab=(e.getAttribute('aria-label')||e.textContent||e.name||e.tagName).trim().slice(0,28);
          return [e.tagName+'.'+(e.className+'').split(' ')[0],lab,vis,r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight+2000&&s.visibility!=='hidden'&&s.opacity!=='0']})()""")
        if not r: continue
        key=r[0]+' '+r[1]
        if key in seen: continue
        seen.append(key)
        if not r[2]: bad[r[0]]+=1
        if not r[3]: hid[key]+=1
      print(u,'éléments atteints:',len(seen),'sans contour visible:',dict(bad),'invisibles:',list(hid)[:6])
    await b.close()
asyncio.run(m())
