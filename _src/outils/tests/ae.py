import asyncio,sys
from playwright.async_api import async_playwright
u=sys.argv[1]; tag=sys.argv[2] if len(sys.argv)>2 else 'av'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      pg=await b.new_page(viewport=vp,is_mobile=mob,has_touch=mob,device_scale_factor=2 if mob else 1)
      await pg.goto('http://localhost:8772'+u); await pg.wait_for_timeout(600)
      el=pg.locator('.ap-f'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(1500)
      await el.screenshot(path='/tmp/qa/ae-%s-%s.png'%(tag,nom))
    await b.close()
asyncio.run(m())
