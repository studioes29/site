import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); pg=await ctx.new_page()
    for u,sel in [('/metiers/sites/','.rail'),('/metiers/culture/','.cz-c'),('/metiers/sites/','.grp')]:
      await pg.goto('http://localhost:8772'+u); await pg.wait_for_timeout(900)
      await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'center'}})"); await pg.wait_for_timeout(900)
      cdp=await ctx.new_cdp_session(pg)
      bx=await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return [r.left+r.width*.7,r.top+r.height*.5]}})()")
      top=await pg.evaluate(f"document.elementFromPoint({bx[0]},{bx[1]}).className")
      x,y=bx
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
      for k in range(1,16):
        await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x-k*16,'y':y}]}); await asyncio.sleep(.016)
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
      await pg.wait_for_timeout(900)
      print(u,sel,await pg.evaluate(f"document.querySelector('{sel}').scrollLeft"),'élément touché:',top)
    await b.close()
asyncio.run(main())
