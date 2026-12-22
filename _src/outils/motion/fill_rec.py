"""Films du site Fill pour la page projet (accueil, simulateur, bilan, méthode). Site Fill en local sur le port 8793.
Usage : python3 fill_rec.py [accueil simu simu-m bilan bilan-m fonct]   -> projets/fill/mo/<nom>.mp4 et .webp"""
import asyncio, os, shutil, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.dirname(ICI)]
import rec, fill_captures as fc
from playwright.async_api import async_playwright
B, MO = fc.B, fc.S + 'projets/fill/mo/'

async def ouvre(p, mob):
    b = await p.chromium.launch(executable_path=fc.CH)
    c = await b.new_context(viewport={'width': 390, 'height': 844} if mob else {'width': 1280, 'height': 800}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob, locale='fr-FR', bypass_csp=True)
    await c.add_init_script(rec.GLISSE + (rec.DOIGT if mob else rec.CURSEUR))
    async def faux(r):
        if 'lire' in (r.request.post_data or ''): await asyncio.sleep(2.2)
        await r.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*'}, json=fc.bilan())
    await c.route('**/functions/v1/**', faux); pg = await c.new_page()
    return b, pg, await c.new_cdp_session(pg)

async def scene(nom):
    mob = nom.endswith('-m')
    async with async_playwright() as p:
        b, x, cdp = await ouvre(p, mob); f = rec.Film(x, cdp, 780 if mob else 1280, 1688 if mob else 800); t = x.wait_for_timeout
        async def clic(l):
            await l.scroll_into_view_if_needed(); bb = await l.bounding_box(); cx, cy = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
            if mob:
                await x.evaluate('([x,y])=>__doigt(x,y,1)', [cx, cy]); await t(260); await l.click(); await t(160); await x.evaluate('__doigt(0,0,0)')
            else: await x.mouse.move(cx, cy, steps=26); await t(160); await l.click()
        async def va(sel, d=1500, m=90): await x.evaluate('([s,d,m])=>__glisse(Math.max(0,__haut(s)-m),d)', [sel, d, m])
        async def bas(px, d=1500): await x.evaluate('([p,d])=>__glisse(scrollY+p,d)', [px, d])
        u = {'accueil': '', 'simu': 'simulateur/', 'bilan': 'diagnostic-express/', 'fonct': 'fonctionnement/'}[nom.replace('-m', '')]
        await x.goto(B + u); await t(1200 if u else 300); await f.debut()
        if nom == 'accueil':
            await t(3000); await clic(x.locator('.ou .ch button, .ou .ch a, .ou .ch [role=tab]').nth(1)); await t(2600); await clic(x.locator('.ou .ch button, .ou .ch a, .ou .ch [role=tab]').first); await t(1500)
            for _ in range(5): await bas(640, 1500); await t(1100)
        elif nom.startswith('simu'):
            await t(700); await clic(x.get_by_text('Commune', exact=True).first); await t(1500)
            pl = x.locator('main button:visible', has_text='+'); n = await pl.count()
            pl = pl if n else x.locator('main button[aria-label*="jouter"]:visible')
            for i in (0, 0, 1): await clic(pl.nth(i)); await t(450)
            await t(700); await bas(560 if not mob else 620, 1500); await t(900); await bas(560 if not mob else 700, 1500); await t(1300)
        elif nom.startswith('bilan'):
            i = x.locator('.bl-f input[name=site]'); await clic(i); await x.keyboard.type('mairie-lanvizec.fr', delay=65); await t(300)
            await clic(x.locator('[data-p=commune]')); await t(500); await clic(x.locator('.bl-f .bt.pl')); await t(1300)
            for r in ('plus', '0', 'non'): await clic(x.locator('.bl-q [data-r="%s"]' % r)); await t(900)
            await x.wait_for_selector('.bl-r:not([hidden]) .bl-k'); await t(2600)
            await va('.bl-k', 1300, 120); await t(1500)
            if mob: await bas(700, 1300); await t(600)
            await va('.bl-4', 1900, 12); await t(2600)
            if mob: await bas(560, 1500); await t(1600)
        else:
            await t(1800)
            for _ in range(4): await bas(520, 1600); await t(1000)
            await x.goto(B + 'calendrier/'); await t(1200)
            n = x.locator('.tr-m li button')
            for i in (0, 1, 4, 7): await clic(n.nth(i)); await t(600)
            await t(900)
        await f.fin('fill-' + nom, 600 if mob else 1280); await b.close()
    for e in ('mp4', 'webp'): shutil.copy('%s/fill-%s.%s' % (rec.OUT, nom, e), MO + nom + '.' + e)

if __name__ == '__main__':
    for n in sys.argv[1:] or ['accueil', 'simu', 'simu-m', 'bilan', 'bilan-m', 'fonct']: asyncio.run(scene(n))
