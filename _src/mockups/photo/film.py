import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);p=await b.new_page(viewport={'width':1280,'height':800},device_scale_factor=1.5)
    await p.goto('file:///home/claude/w/mk/fl/flip.html');await p.wait_for_timeout(2500);d=await p.evaluate('DUREE');n=int(d*30)+1;print(d,n)
    L=range(n) if len(sys.argv)<2 else [int(x) for x in sys.argv[1:]]
    for i in L:
      await p.evaluate(f'rendu({i/30})');await p.screenshot(path=f'f/{i:04d}.jpg',type='jpeg',quality=95)
asyncio.run(main())
