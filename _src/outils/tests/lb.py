import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for mob in (False,True):
      ctx=await b.new_context(viewport={'width':390,'height':844} if mob else {'width':1440,'height':900},is_mobile=mob,has_touch=mob)
      await ctx.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
      async def faux(route): await route.fulfill(status=200,content_type='application/json',body='{}')
      await ctx.route('**/functions/v1/formulaire', faux)
      pg=await ctx.new_page(); err=[]; pg.on('pageerror',lambda e: err.append(str(e)[:100]))
      await pg.goto('http://localhost:8772/bekar/'); await pg.wait_for_timeout(900)
      await pg.locator('.rp-g a').nth(2).click(); await pg.wait_for_timeout(900)
      a=await pg.evaluate("[!document.querySelector('#lb').hidden, document.querySelector('#lbC').textContent]")
      await (pg.keyboard.press('ArrowRight') if mob else pg.click('#lbN')); await pg.wait_for_timeout(500)
      c=await pg.evaluate("document.querySelector('#lbC').textContent")
      await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
      f=await pg.evaluate("document.querySelector('#lb').hidden")
      print('mobile' if mob else 'ordi','visionneuse',a,'->',c,'fermée:',f, err)
      # devis : la fenêtre se ferme-t-elle après l'envoi ?
      await pg.goto('http://localhost:8772/metiers/sites/'); await pg.wait_for_timeout(900)
      bt=pg.locator('.fo-c .bt').first; await bt.scroll_into_view_if_needed(); await bt.click(); await pg.wait_for_timeout(900)
      await pg.fill('#ecrire [name=nom]','Test'); await pg.fill('#ecrire [name=email]','t@exemple.fr'); await pg.click('#ecrire button[type=submit]'); await pg.wait_for_timeout(2000)
      print(' devis après envoi :', await pg.evaluate("[document.querySelector('#shM').hidden, document.querySelector('#shM').className, (document.querySelector('#toast')||{}).textContent]"))
      await ctx.close()
    await b.close()
asyncio.run(main())
