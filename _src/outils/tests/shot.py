import asyncio,sys
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    mob=sys.argv[3]=='m'
    pg=await b.new_page(viewport={'width':390,'height':844} if mob else {'width':1440,'height':900},is_mobile=mob,has_touch=mob,device_scale_factor=2 if mob else 1)
    await pg.goto('http://localhost:8772'+sys.argv[1]); await pg.wait_for_timeout(800)
    el=pg.locator(sys.argv[2]).first; await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(1500)
    await el.screenshot(path=sys.argv[4])
    await b.close()
asyncio.run(m())
