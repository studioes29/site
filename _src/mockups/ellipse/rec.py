import asyncio,sys
from playwright.async_api import async_playwright
async def m():
  out=sys.argv[1];n=int(sys.argv[2]);fps=30
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1280,'height':800})
    await pg.goto('file:///tmp/e25/mo/index.html');await pg.wait_for_timeout(800)
    for i in range(n):
      await pg.evaluate(f'rendu({i/fps})');await pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=94)
    await b.close()
asyncio.run(m())
