import asyncio,sys
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    mob=sys.argv[3]=='m'
    pg=await b.new_page(viewport={'width':390,'height':844} if mob else {'width':1440,'height':900},is_mobile=mob,has_touch=mob)
    await pg.goto('http://localhost:8772'+sys.argv[1]); await pg.wait_for_timeout(1200)
    print(await pg.evaluate(sys.argv[2]))
    await b.close()
asyncio.run(m())
