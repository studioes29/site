import asyncio, sys
from rec import Film
from playwright.async_api import async_playwright
async def film(p, nom, etapes):
    b = await p.chromium.launch(); c = await b.new_context(viewport={'width':1280,'height':800}); pg = await c.new_page(); cdp = await c.new_cdp_session(pg)
    await pg.goto('http://localhost:8792/livre.html'); await pg.wait_for_timeout(1200)
    f = Film(pg, cdp, 1280, 800); await f.debut()
    # le screencast n'envoie une image que si la page change : une petite animation invisible garde le rythme
    await pg.evaluate("(()=>{const d=document.createElement('i');d.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:.01;background:#000';document.body.appendChild(d);let k=0;setInterval(()=>{d.style.left=(k++%2)+'px'},33)})()")
    for e in etapes:
        if isinstance(e, (int, float)): await pg.wait_for_timeout(int(e * 1000))
        else: await pg.evaluate(e)
    await f.fin(nom, 1280); await b.close()
async def main():
    async with async_playwright() as p:
        await film(p, 'mjc-couv', [1.6, 'tourne()', 1.8, 'tourne()', .1, 'tourne()', .1, 'tourne()', 2.4, 'retourne()', .1, 'retourne()', .1, 'retourne()', .1, 'retourne()', 1.6])
        await film(p, 'mjc-pages', [.8, 'tourne()', 2.2, 'tourne()', 2.6, 'tourne()', 2.6, 'retourne()', 1.6, 'retourne()', 1.2])
asyncio.run(main())
