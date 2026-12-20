import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nom,(w,h,t) in {'o':(1440,810,False),'m':(390,844,True)}.items():
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if t else 1,is_mobile=t,has_touch=t); pg=await ctx.new_page(); err=[]
            pg.on('pageerror',lambda e: err.append('JS '+str(e)[:200])); pg.on('console',lambda m: err.append('console '+m.text[:200]) if m.type=='error' else None)
            pg.on('response',lambda r: err.append('%d %s'%(r.status,r.url[-70:])) if r.status>=400 else None)
            await pg.goto('http://localhost:8772/'); await pg.wait_for_timeout(4500)
            await pg.screenshot(path=f'/tmp/cap/v10_{nom}_0.jpg',type='jpeg',quality=80)
            # menu
            await pg.click('.burger'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'/tmp/cap/v10_{nom}_menu.jpg',type='jpeg',quality=80)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(900)
            # parcours de la page
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(150)
            # message
            await pg.evaluate("document.querySelector('#contact').scrollIntoView()"); await pg.wait_for_timeout(1500)
            await pg.click('.cc-b'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/cap/v10_{nom}_msg.jpg',type='jpeg',quality=80)
            note=await pg.inner_text('#note')
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
            await pg.click('.pied [data-legal]'); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'/tmp/cap/v10_{nom}_leg.jpg',type='jpeg',quality=80)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
            # FAQ
            await pg.evaluate("document.querySelector('#questions').scrollIntoView()"); await pg.wait_for_timeout(1200)
            await pg.click('.q:nth-child(3) button'); await pg.wait_for_timeout(900)
            ouv=await pg.evaluate("[...document.querySelectorAll('.q.ouvert')].length")
            # lien d'une carte projet
            await pg.evaluate("document.querySelector('#projets').scrollIntoView()"); await pg.wait_for_timeout(1500)
            href=await pg.get_attribute('.fiche.pj','href')
            (await pg.hover('.fiche.pj', force=True)) if not t else None; await pg.wait_for_timeout(400); await pg.click('.fiche.pj', force=bool(t)); await pg.wait_for_timeout(1500)
            print(nom,'| note:',note,'| faq ouvertes:',ouv,'| projet ->',pg.url,'(',href,')')
            # retour, clic sur le grand tirage
            await pg.goto('http://localhost:8772/'); await pg.wait_for_timeout(4500)
            box=await pg.evaluate("(()=>{const r=document.querySelector('[data-o=helena]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
            if t: await pg.touchscreen.tap(*box)
            else: await pg.mouse.click(*box)
            await pg.wait_for_timeout(1500); print(nom,'| clic tirage ->',pg.url)
            print(nom,'erreurs:',err or 'aucune'); await ctx.close()
        await b.close()
asyncio.run(main())
