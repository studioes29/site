import asyncio, json
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      pg=await b.new_page(viewport=vp,is_mobile=mob,has_touch=mob,device_scale_factor=2 if mob else 1)
      errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
      async def fn(route):
        d=json.loads(route.request.post_data or '{}'); a=d.get('action')
        await asyncio.sleep(.3)
        if a=='chercher': body={'resultats':[{'id':'x1','nom':'Boulangerie du Port','lieu':'Quai Brizeux, Quimperlé'},{'id':'x2','nom':'Boulangerie du Bourg','lieu':'Rue Savary, Quimperlé'}]}
        elif a=='preparer': body={'id':'demo'}
        elif a=='debloquer': body={'url':'/apercu/voir/?a=demo'}
        else: body={}
        await route.fulfill(status=200,content_type='application/json',body=json.dumps(body),headers={'access-control-allow-origin':'*'})
      await pg.route('**/functions/v1/apercu**',fn)
      await pg.goto('http://localhost:8772/metiers/sites/'); await pg.wait_for_timeout(500)
      el=pg.locator('.ap-f'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(900)
      await pg.click('#ae-f1 .bt'); await pg.wait_for_timeout(400); await el.screenshot(path='/tmp/qa/f0-%s.png'%nom)
      await pg.fill('#ae-f1 [name=nom]','Boulangerie'); await pg.fill('#ae-f1 [name=ville]','Quimperlé'); await pg.click('#ae-f1 .bt'); await pg.wait_for_timeout(1200)
      await el.screenshot(path='/tmp/qa/f1-%s.png'%nom)
      await pg.click('#ae-res button >> nth=0'); await pg.wait_for_timeout(900); await el.screenshot(path='/tmp/qa/f2-%s.png'%nom)
      await pg.click('#ae-f3 .bt'); await pg.wait_for_timeout(900); await el.screenshot(path='/tmp/qa/f3-%s.png'%nom)
      await pg.fill('#ae-f4 [name=email]','test@example.com'); await pg.click('#ae-f4 .bt'); await pg.wait_for_timeout(1500); await el.screenshot(path='/tmp/qa/f4-%s.png'%nom)
      print(nom,errs)
    await b.close()
asyncio.run(m())
