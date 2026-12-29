import asyncio
from playwright.async_api import async_playwright
P=['/','/metiers/photographie/','/metiers/culture/','/metiers/sites/','/metiers/outils/','/audit/','/tarifs/','/helena/','/projets/atrium/','/conditions/','/apercu/']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); err=[]; recu=[]
        for nom,(w,h,t) in {'o':(1280,900,False),'m':(390,844,True)}.items():
            ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=t,has_touch=t); pg=await ctx.new_page()
            pg.on('pageerror',lambda e: err.append(pg.url+' '+str(e)[:200]))
            pg.on('response',lambda r: err.append('HTTP %d %s'%(r.status,r.url)) if r.status>=400 and 'localhost' in r.url else None)
            async def faux(route): recu.append(1); await route.fulfill(status=200,content_type='application/json',body='{}')
            await pg.route('**/functions/v1/formulaire', faux)
            if not t:
                for u in P: await pg.goto('http://localhost:8772'+u); await pg.wait_for_timeout(400)
            for u,k in [('/','acc'),('/metiers/sites/','sit')]:
                await pg.goto('http://localhost:8772'+u); await pg.wait_for_timeout(1500)
                if u=='/' and t and await pg.query_selector('.rangee.grande'):
                    await pg.evaluate("document.querySelector('.rangee.grande').scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(1800)
                    await pg.screenshot(path='/tmp/cap/rg_m.png')
                H=await pg.evaluate('document.body.scrollHeight')
                for y in range(0,H,600): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
                await pg.evaluate("(()=>{const e=document.querySelector('#contact');window.scrollTo({top:e.getBoundingClientRect().top+scrollY,behavior:'instant'})})()"); await pg.wait_for_timeout(1400)
                await pg.screenshot(path=f'/tmp/cap/c_{k}_{nom}.png')
                await pg.click('.cc-e:not([hidden]) .cc-m button >> nth=2',timeout=5000); await pg.click('.cc-b'); await pg.wait_for_timeout(300)
                await pg.click('.cc-e:not([hidden]) .cc-m button >> nth=0'); await pg.click('.cc-b'); await pg.wait_for_timeout(300)
                await pg.click('.cc-e:not([hidden]) .cc-m button >> nth=1'); await pg.wait_for_timeout(500)
                await pg.fill('.cc textarea','Un site pour notre salle.'); await pg.click('.cc-b'); await pg.wait_for_timeout(300)
                await pg.fill('.cc [name=nom]','La Soute'); await pg.fill('.cc [name=email]','test@exemple.fr')
                await pg.click('.cc-b'); await pg.wait_for_timeout(1900)
                vis=await pg.evaluate("(()=>{const n=document.querySelector('#toast.on, .note.vue');return n?getComputedStyle(n).visibility:'aucun'})()")
                print(nom,k, await pg.evaluate("document.querySelector('.cc').className"), len(recu), 'toast:',vis)
            await ctx.close()
        print(err or 'aucune erreur'); await b.close()
asyncio.run(main())
