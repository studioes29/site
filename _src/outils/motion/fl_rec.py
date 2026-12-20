import asyncio, sys
from rec import Film, doigt, glisse, ouvre
from playwright.async_api import async_playwright
U = 'http://localhost:8791/'
async def scrolle(pg, dy, ms):
    await pg.evaluate("([dy,ms])=>new Promise(r=>{const e=[...document.querySelectorAll('.ecran')].find(x=>!x.classList.contains('cache')&&!x.classList.contains('dessous'));const y0=e.scrollTop,t0=performance.now();const f=t=>{const k=Math.min(1,(t-t0)/ms);e.scrollTop=y0+dy*(k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2);k<1?requestAnimationFrame(f):r()};requestAnimationFrame(f)})", [dy, ms])
async def debut(p):
    b, pg, cdp = await ouvre(p, True); await pg.goto(U); await pg.wait_for_timeout(300)
    f = Film(pg, cdp, 780, 1688); await f.debut(); return b, pg, f
async def fl_tableau(p):
    b, pg, f = await debut(p); await pg.wait_for_timeout(2600)
    for k in ('Loyer', 'Électricité', 'Logement'):
        await doigt(pg, '#chips .chip[data-k="%s"]' % k); await pg.wait_for_timeout(1700)
    await scrolle(pg, 260, 1200); await pg.wait_for_timeout(800); await scrolle(pg, -260, 1000); await pg.wait_for_timeout(600)
    await f.fin('fl-tableau', 600); await b.close()
async def fl_budget(p):
    b, pg, f = await debut(p); await pg.wait_for_timeout(1200)
    await doigt(pg, '.tab button[data-e=budget]'); await pg.wait_for_timeout(1800)
    await scrolle(pg, 420, 1400); await pg.wait_for_timeout(700); await scrolle(pg, -420, 1100); await pg.wait_for_timeout(400)
    await doigt(pg, '#vers-inv'); await pg.wait_for_timeout(1200)
    await doigt(pg, '#rev'); await pg.evaluate("efface('rev')"); await pg.wait_for_timeout(200); await pg.evaluate("tape('rev','2400')"); await pg.wait_for_timeout(1300)
    await doigt(pg, '#ep'); await pg.evaluate("efface('ep')"); await pg.wait_for_timeout(200); await pg.evaluate("tape('ep','15')"); await pg.wait_for_timeout(1000)
    await scrolle(pg, 300, 1200); await pg.wait_for_timeout(1600)
    await f.fin('fl-budget', 600); await b.close()
async def fl_objectifs(p):
    b, pg, f = await debut(p); await pg.wait_for_timeout(1000)
    await doigt(pg, '.tab button[data-e=objectifs]'); await pg.wait_for_timeout(2200)
    await scrolle(pg, 380, 1300); await pg.wait_for_timeout(600)
    await doigt(pg, '#vers-sem'); await pg.wait_for_timeout(2400)
    await scrolle(pg, 260, 1100); await pg.wait_for_timeout(1400)
    await f.fin('fl-objectifs', 600); await b.close()
async def fl_saisie(p):
    b, pg, f = await debut(p); await pg.wait_for_timeout(1000)
    await doigt(pg, '.tab button[data-e=trans]'); await pg.wait_for_timeout(1400)
    await doigt(pg, '#plus'); await pg.wait_for_timeout(900)
    for t in ('1', '2', ',', '5', '0'):
        await doigt(pg, '#clav b[data-t="%s"]' % t, attente=120); await pg.wait_for_timeout(160)
    await doigt(pg, '#choixcat'); await pg.wait_for_timeout(700)
    await doigt(pg, '#cats2 div[data-n=Sorties]'); await pg.wait_for_timeout(800)
    await doigt(pg, '#ajout'); await pg.wait_for_timeout(2400)
    await f.fin('fl-saisie', 600); await b.close()
SC = {'tableau': fl_tableau, 'budget': fl_budget, 'objectifs': fl_objectifs, 'saisie': fl_saisie}
async def main():
    async with async_playwright() as p:
        for n in sys.argv[1:]: await SC[n](p)
asyncio.run(main())
