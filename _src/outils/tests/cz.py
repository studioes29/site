import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    await pg.goto('http://localhost:8772/metiers/culture/'); await pg.wait_for_timeout(800)
    print(await pg.evaluate("""(()=>{const c=document.querySelector('.cz-c');if(!c)return 'none';const s=getComputedStyle(c);const o={sw:c.scrollWidth,cw:c.clientWidth,ox:s.overflowX,ta:s.touchAction,kids:[...c.children].map(k=>k.tagName+'.'+k.className+' ta='+getComputedStyle(k).touchAction+' pos='+getComputedStyle(k).position)};let e=c;const anc=[];while(e=e.parentElement){const t=getComputedStyle(e);if(t.touchAction!='auto'||t.overflowX!='visible')anc.push(e.tagName+'.'+e.className+' '+t.touchAction+' '+t.overflowX)};o.anc=anc;return o})()"""))
    await b.close()
asyncio.run(m())
