import asyncio,sys
from playwright.async_api import async_playwright
# rec3d.py url out ts|n  : ts = liste de temps (essai) ou nombre d'images à 30 i/s
async def m():
  url,out,arg=sys.argv[1],sys.argv[2],sys.argv[3]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':1280,'height':800})
    msgs=[];pg.on('console',lambda m:msgs.append(m.text));pg.on('pageerror',lambda e:msgs.append(str(e)))
    await pg.goto(url);
    for _ in range(200):
      await pg.wait_for_timeout(200)
      try:
        if await pg.evaluate('window.pret&&window.pret()'):break
      except Exception: pass
    print('erreurs',msgs[:5])
    ts=[float(x) for x in arg.split(',')] if ',' in arg else [i/30 for i in range(int(arg))]
    for i,t in enumerate(ts):
      await pg.evaluate(f'rendu({t})');await pg.evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');await pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
