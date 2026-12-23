"""Films des sites réalisés : la page est pilotée par Playwright et filmée image par image (capture d'écran du navigateur, CDP).
Usage : python3 rec.py <scénario> [...]  -> /home/claude/mot/out/<nom>.mp4 et .webp (image d'attente)."""
import asyncio, base64, os, subprocess, sys, json
from playwright.async_api import async_playwright

OUT = '/home/claude/mot/out'; os.makedirs(OUT, exist_ok=True)
BASE = 'http://localhost:8781'

CURSEUR = r"""
const __pose = f => document.readyState === 'loading' ? addEventListener('DOMContentLoaded', f) : f();
__pose(() => { if (window.__cur) return; const c = document.createElement('div'); window.__cur = c;
  c.style.cssText = 'position:fixed;left:0;top:0;width:22px;height:22px;z-index:2147483647;pointer-events:none;transform:translate(-100px,-100px);transition:transform .0s';
  c.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22"><path d="M4 2l15 9.5-6.6 1.4 3.9 7.3-2.6 1.4-3.9-7.3L4 19z" fill="#111" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>';
  document.documentElement.appendChild(c);
  addEventListener('mousemove', e => { c.style.transform = `translate(${e.clientX - 3}px,${e.clientY - 2}px)`; }, true);
  addEventListener('mousedown', e => { const r = document.createElement('div'); r.style.cssText = `position:fixed;left:${e.clientX - 18}px;top:${e.clientY - 18}px;width:36px;height:36px;border-radius:50%;border:2px solid rgba(20,20,20,.55);z-index:2147483646;pointer-events:none;transition:transform .5s ease,opacity .5s ease`; document.documentElement.appendChild(r); requestAnimationFrame(() => { r.style.transform = 'scale(1.5)'; r.style.opacity = '0'; }); setTimeout(() => r.remove(), 600); }, true);
});
"""
DOIGT = r"""
const __pose = f => document.readyState === 'loading' ? addEventListener('DOMContentLoaded', f) : f();
__pose(() => { if (window.__cur) return; const c = document.createElement('div'); window.__cur = c;
  c.style.cssText = 'position:fixed;left:0;top:0;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(255,255,255,.35);box-shadow:0 0 0 1.5px rgba(20,20,20,.35);z-index:2147483647;pointer-events:none;opacity:0;transition:opacity .25s';
  document.documentElement.appendChild(c);
  window.__doigt = (x, y, on) => { c.style.left = x + 'px'; c.style.top = y + 'px'; c.style.opacity = on ? 1 : 0; };
});
"""
GLISSE = r"""
window.__glisse = (y, ms) => new Promise(res => { const y0 = scrollY, t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / ms), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; scrollTo(0, y0 + (y - y0) * e); k < 1 ? requestAnimationFrame(f) : res(); }; requestAnimationFrame(f); });
window.__haut = sel => { const e = document.querySelector(sel); return e ? e.getBoundingClientRect().top + scrollY : 0; };
"""

class Film:
    def __init__(s, pg, cdp, w, h): s.pg, s.cdp, s.w, s.h, s.fr = pg, cdp, w, h, []
    async def debut(s):
        async def frame(ev):
            s.fr.append((ev['metadata']['timestamp'], ev['data']))
            try: await s.cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
            except Exception: pass
        s.cdp.on('Page.screencastFrame', lambda ev: asyncio.ensure_future(frame(ev)))
        await s.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 90, 'maxWidth': s.w, 'maxHeight': s.h, 'everyNthFrame': 1})
    async def fin(s, nom, larg):
        await s.pg.wait_for_timeout(300)
        await s.cdp.send('Page.stopScreencast')
        d = os.path.join(OUT, nom + '_f'); os.makedirs(d, exist_ok=True)
        for f in os.listdir(d): os.remove(os.path.join(d, f))
        lst = []
        fr = sorted(s.fr)
        for i, (t, b) in enumerate(fr):
            p = os.path.join(d, '%05d.jpg' % i); open(p, 'wb').write(base64.b64decode(b))
            dur = (fr[i + 1][0] - t) if i + 1 < len(fr) else 1.0
            lst.append("file '%s'\nduration %.4f" % (p, max(0.001, min(dur, 3))))
        lst.append("file '%s'" % os.path.join(d, '%05d.jpg' % (len(fr) - 1)))
        open(os.path.join(d, 'l.txt'), 'w').write('\n'.join(lst))
        mp4 = os.path.join(OUT, nom + '.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'l.txt'),
                        '-vf', 'fps=30,scale=%d:-2:flags=lanczos' % larg, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
                        '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', mp4], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(d, '%05d.jpg' % min(len(fr) - 1, 3)), '-vf', 'scale=%d:-2' % larg,
                        '-quality', '78', os.path.join(OUT, nom + '.webp')], check=True)
        print(nom, len(fr), 'images', '%.1f s' % (fr[-1][0] - fr[0][0]), '%d ko' % (os.path.getsize(mp4) // 1024))

async def ouvre(p, mobile=False):
    b = await p.chromium.launch(args=['--lang=fr-FR'], env={**os.environ, 'LANG': 'fr_FR.UTF-8', 'LANGUAGE': 'fr'})
    if mobile: ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='fr-FR', timezone_id='Europe/Paris')
    else: ctx = await b.new_context(viewport={'width': 1280, 'height': 800}, device_scale_factor=1, locale='fr-FR', timezone_id='Europe/Paris')
    await ctx.add_init_script(GLISSE + (DOIGT if mobile else CURSEUR))
    # aucun envoi réel : les services du site répondent comme en production
    async def faux(route):
        u = route.request.url
        if 'formulaire' in u:
            await route.fulfill(status=303, headers={'Location': BASE + '/?rdv=envoye#rdv'}, body='')
        elif 'gift-check' in u:
            used = 'PT-7RQM' in u
            await route.fulfill(status=200, content_type='application/json', body=json.dumps({'found': True, 'paid': True, 'used': '12/12/2026' if used else None, 'expired': False, 'amount': 80 if used else 50, 'pour': 'Marion' if used else 'Thomas', 'date': 1764000000 if used else 1766000000}))
        else: await route.fulfill(status=200, content_type='application/json', body='{"ok":true}')
    await ctx.route('**/functions/v1/**', faux)
    await ctx.route('**/cdnjs.cloudflare.com/**', lambda r: r.abort())
    pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg)
    return b, pg, cdp

async def souris(pg, sel, n=0, dx=.5, dy=.5, pas=22, clic=True, attente=350):
    el = pg.locator(sel).nth(n); await el.wait_for(state='visible'); await pg.wait_for_timeout(60); bb = await el.bounding_box()
    vh = await pg.evaluate('innerHeight')
    if bb['y'] < 40 or bb['y'] + bb['height'] > vh - 40:
        y0 = await pg.evaluate('scrollY'); await glisse(pg, y0 + bb['y'] - vh * .55, 700); await pg.wait_for_timeout(150); bb = await el.bounding_box()
    x, y = bb['x'] + bb['width'] * dx, bb['y'] + bb['height'] * dy
    await pg.mouse.move(x, y, steps=pas); await pg.wait_for_timeout(attente)
    if clic: await pg.mouse.down(); await pg.wait_for_timeout(70); await pg.mouse.up()

async def doigt(pg, sel, n=0, attente=300):
    el = pg.locator(sel).nth(n); await el.wait_for(state='visible'); await pg.wait_for_timeout(60); bb = await el.bounding_box()
    vh = await pg.evaluate('innerHeight')
    if bb['y'] < 60 or bb['y'] + bb['height'] > vh - 60:
        y0 = await pg.evaluate('scrollY'); await glisse(pg, y0 + bb['y'] - vh * .5, 700); await pg.wait_for_timeout(150); bb = await el.bounding_box()
    x, y = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
    await pg.evaluate('([x,y]) => __doigt(x,y,1)', [x, y]); await pg.wait_for_timeout(attente)
    await el.tap(); await pg.wait_for_timeout(120); await pg.evaluate('([x,y]) => __doigt(x,y,0)', [x, y])

async def glisse(pg, y, ms):
    await pg.evaluate('([y,ms]) => __glisse(y,ms)', [y, ms])

async def tape(pg, sel, txt, delai=55):
    await souris(pg, sel, pas=14, attente=150); await pg.keyboard.type(txt, delay=delai)

# ---------------------------------------------------------------- scénarios Pierceval
async def pv_accueil(p):
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(1500)
    await pg.mouse.move(900, 420)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.wait_for_timeout(1600)
    y = await pg.evaluate("__haut('#t-metiers') - 120"); await glisse(pg, y, 2600); await pg.wait_for_timeout(900)
    await pg.mouse.move(420, 520, steps=30); await pg.wait_for_timeout(700); await pg.mouse.move(860, 520, steps=30); await pg.wait_for_timeout(1300)
    y = await pg.evaluate("__haut('#realisations') - 60"); await glisse(pg, y, 2600); await pg.wait_for_timeout(1500)
    await f.fin('pv-accueil', 1280); await b.close()

async def centre(pg, sel, dy=0):
    await pg.evaluate("([s,d]) => { const e = document.querySelector(s), r = e.getBoundingClientRect(); scrollTo(0, r.top + scrollY - Math.max(0, (innerHeight - r.height) / 2) + d); }", [sel, dy])

async def pv_rdv(p):
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await centre(pg, '#booker'); await pg.wait_for_timeout(1400)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(820, 700); await pg.wait_for_timeout(800)
    await souris(pg, '.choice[data-type=piercing]'); await pg.wait_for_timeout(1000)
    await souris(pg, '#pierceOpts button', 2); await pg.wait_for_timeout(700)
    await souris(pg, '#nextBtn'); await pg.wait_for_timeout(1000)
    await souris(pg, '#days button:not([disabled])', 4); await pg.wait_for_timeout(800)
    await souris(pg, '#slots button:not(.grp)', 2); await pg.wait_for_timeout(600)
    await souris(pg, '#nextBtn'); await pg.wait_for_timeout(900)
    await tape(pg, '#prenom', 'Léa'); await tape(pg, '#nom', 'Morvan'); await tape(pg, '#tel', '06 12 34 56 78', 35); await tape(pg, '#mail', 'lea.morvan@mail.fr', 30)
    await pg.wait_for_timeout(400); await souris(pg, '#nextBtn'); await pg.wait_for_timeout(1600)
    await souris(pg, '#nextBtn'); await pg.wait_for_timeout(500)
    await pg.wait_for_function("document.querySelector('[data-step=sent]') && document.querySelector('[data-step=sent]').classList.contains('on')", timeout=8000)
    await centre(pg, '#booker'); await pg.wait_for_timeout(2600)
    await f.fin('pv-rdv', 1280); await b.close()

async def pv_galerie(p):
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await pg.evaluate("scrollTo(0, __haut('#realisations') - 30)"); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(700, 600); await pg.wait_for_timeout(800)
    for k in (1, 2, 0):
        await souris(pg, '#filters button', k); await pg.wait_for_timeout(1400)
    await souris(pg, '#gallery > *', 1); await pg.wait_for_timeout(1500)
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1200); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1200)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(900)
    await f.fin('pv-galerie', 1280); await b.close()

async def pv_galerie_m(p):
    b, pg, cdp = await ouvre(p, True); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await pg.evaluate("scrollTo(0, __haut('#realisations') - 20)"); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 780, 1688); await f.debut(); await pg.wait_for_timeout(900)
    await doigt(pg, '#filters button', 1); await pg.wait_for_timeout(1300)
    await doigt(pg, '#filters button', 0); await pg.wait_for_timeout(1100)
    y = await pg.evaluate("scrollY + 600"); await glisse(pg, y, 1600); await pg.wait_for_timeout(500)
    await doigt(pg, '#gallery > *', 3); await pg.wait_for_timeout(1500)
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1200)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(900)
    await f.fin('pv-galerie-m', 600); await b.close()

async def pv_cadeau(p):
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await centre(pg, '.gift'); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(640, 650); await pg.wait_for_timeout(700)
    await souris(pg, '#amounts button', 2); await pg.wait_for_timeout(600)
    await tape(pg, '#gDe', 'Julie'); await tape(pg, '#gPour', 'Thomas'); await tape(pg, '#gMsg', 'Joyeux anniversaire !', 40)
    await tape(pg, '#gMail', 'julie@mail.fr', 30); await pg.wait_for_timeout(700)
    await souris(pg, '#giftBtn'); await pg.wait_for_timeout(700)
    await centre(pg, '#giftOk', -20); await pg.wait_for_timeout(2800)
    await f.fin('pv-cadeau', 1280); await b.close()

async def pv_verif(p):
    b, pg, cdp = await ouvre(p, True); await pg.goto(BASE + '/verifier.html'); await pg.wait_for_timeout(1200)
    f = Film(pg, cdp, 780, 1688); await f.debut(); await pg.wait_for_timeout(900)
    await doigt(pg, '#c'); await pg.keyboard.type('PT-4K7Q-2W9D', delay=70); await pg.wait_for_timeout(400)
    await doigt(pg, '#f button'); await pg.wait_for_timeout(2200)
    await pg.fill('#c', ''); await doigt(pg, '#c'); await pg.keyboard.type('PT-7RQM-K3XA', delay=70); await pg.wait_for_timeout(400)
    await doigt(pg, '#f button'); await pg.wait_for_timeout(2400)
    await f.fin('pv-verif', 600); await b.close()

async def pv_soins(p):
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await centre(pg, '.heal'); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(640, 650); await pg.wait_for_timeout(700)
    await souris(pg, '#hQuick button', 2); await pg.wait_for_timeout(1500)
    await souris(pg, '#hQuick button', 0); await pg.wait_for_timeout(1300)
    await souris(pg, '#hKind button', 1); await pg.wait_for_timeout(900)
    await souris(pg, '#hType button', 1); await pg.wait_for_timeout(900)
    await souris(pg, '#hQuick button', 3); await pg.wait_for_timeout(2200)
    await f.fin('pv-soins', 1280); await b.close()

async def pv_soins_m(p):
    b, pg, cdp = await ouvre(p, True); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await pg.evaluate("scrollTo(0, __haut('.heal') - 30)"); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 780, 1688); await f.debut(); await pg.wait_for_timeout(800)
    await doigt(pg, '#hQuick button', 1); await pg.wait_for_timeout(1300)
    y = await pg.evaluate("__haut('#healOut') - 120"); await glisse(pg, y, 1400); await pg.wait_for_timeout(1400)
    y = await pg.evaluate("__haut('.heal') - 30"); await glisse(pg, y, 1200)
    await doigt(pg, '#hQuick button', 3); await pg.wait_for_timeout(900)
    y = await pg.evaluate("__haut('#healOut') - 120"); await glisse(pg, y, 1400); await pg.wait_for_timeout(1600)
    await f.fin('pv-soins-m', 600); await b.close()

async def pv_contact(p):
    # le film s'ouvre sur le plan (c'est ce que dit la rubrique), puis descend jusqu'aux horaires et aux contacts
    b, pg, cdp = await ouvre(p); await pg.goto(BASE + '/'); await pg.wait_for_timeout(800)
    await pg.evaluate("scrollTo(0, __haut('#contact'))"); await pg.wait_for_timeout(2500)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(420, 560); await pg.wait_for_timeout(500)
    await pg.mouse.move(330, 300, steps=45); await pg.wait_for_timeout(900)
    await souris(pg, '#contact .btn-pink', clic=False, pas=34); await pg.wait_for_timeout(1200)
    y = await pg.evaluate("document.documentElement.scrollHeight - innerHeight"); await glisse(pg, y, 2000); await pg.wait_for_timeout(300)
    await pg.mouse.move(560, 380, steps=34); await pg.wait_for_timeout(1700)
    await f.fin('pv-contact', 1280); await b.close()

async def pv_mobile(p):
    b, pg, cdp = await ouvre(p, True); await pg.goto(BASE + '/'); await pg.wait_for_timeout(1500)
    f = Film(pg, cdp, 780, 1688); await f.debut(); await pg.wait_for_timeout(1300)
    await doigt(pg, '.nav-burger'); await pg.wait_for_timeout(1500)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
    for sel, ms, att in (('#t-metiers', 2000, 900), ('#realisations', 2000, 900), ('#booker', 2000, 500)):
        y = await pg.evaluate(f"__haut('{sel}') - 60"); await glisse(pg, y, ms); await pg.wait_for_timeout(att)
    await doigt(pg, '.choice[data-type=tattoo]'); await pg.wait_for_timeout(1400)
    for sel in ('#cadeau', '#faq'):
        y = await pg.evaluate(f"__haut('{sel}') - 40"); await glisse(pg, y, 2200); await pg.wait_for_timeout(1100)
    y = await pg.evaluate("document.documentElement.scrollHeight - innerHeight"); await glisse(pg, y, 2000); await pg.wait_for_timeout(1400)
    await f.fin('pv-mobile', 600); await b.close()

# ---------------------------------------------------------------- scénarios Fill
FILL = 'http://localhost:8782'
async def ouvre_f(p, mobile=False):
    b, pg, cdp = await ouvre(p, mobile)
    await pg.context.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.fallback())
    return b, pg, cdp

async def fi_accueil(p):
    b, pg, cdp = await ouvre_f(p); await pg.goto(FILL + '/'); await pg.wait_for_timeout(300)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(900, 300); await pg.wait_for_timeout(3200)
    await souris(pg, "button[data-v=e]"); await pg.wait_for_timeout(1800)
    y = await pg.evaluate("scrollY + 700"); await glisse(pg, y, 1800); await pg.wait_for_timeout(1200)
    y = await pg.evaluate("scrollY + 1500"); await glisse(pg, y, 2600); await pg.wait_for_timeout(1400)
    await glisse(pg, 0, 1800); await pg.wait_for_timeout(500)
    await souris(pg, "button[data-v=c]"); await pg.wait_for_timeout(2200)
    await f.fin('fi-accueil', 1280); await b.close()

async def _questions(pg, clic):
    await clic("main :text('Quelques questions')"); await pg.wait_for_timeout(1000)
    for t in ('Une commune', '2 000 à 8 000', 'Une personne, en plus'):
        await clic("main label:visible:has-text('%s')" % t); await pg.wait_for_timeout(1000)
    for t in ('Site internet', 'Facebook', 'Bulletin ou magazine'):
        await clic("main label:visible:has-text('%s')" % t); await pg.wait_for_timeout(250)
    await clic("main button:visible:has-text('Continuer')"); await pg.wait_for_timeout(1000)
    await clic("main label:visible:has-text('Chaque semaine')"); await pg.wait_for_timeout(1400)
    for t in ('Les publications sont irrégulières', 'Le bulletin prend trop de temps'):
        await clic("main label:visible:has-text('%s')" % t); await pg.wait_for_timeout(350)
    await pg.wait_for_timeout(500)
    await clic("main button:visible:has-text('Voir ma proposition')"); await pg.wait_for_timeout(1600)

async def fi_simu(p):
    b, pg, cdp = await ouvre_f(p); await pg.goto(FILL + '/simulateur/'); await pg.wait_for_timeout(1200)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(700, 500); await pg.wait_for_timeout(700)
    await _questions(pg, lambda s: souris(pg, s, pas=16))
    y = await pg.evaluate("scrollY + 520"); await glisse(pg, y, 2200); await pg.wait_for_timeout(2400)
    await f.fin('fi-simu', 1280); await b.close()

async def fi_simu_m(p):
    b, pg, cdp = await ouvre_f(p, True); await pg.goto(FILL + '/simulateur/'); await pg.wait_for_timeout(1200)
    f = Film(pg, cdp, 780, 1688); await f.debut(); await pg.wait_for_timeout(700)
    await _questions(pg, lambda s: doigt(pg, s, attente=220))
    y = await pg.evaluate("scrollY + 600"); await glisse(pg, y, 2000); await pg.wait_for_timeout(2200)
    await f.fin('fi-simu-m', 600); await b.close()

async def fi_fonct(p):
    b, pg, cdp = await ouvre_f(p); await pg.goto(FILL + '/fonctionnement/'); await pg.wait_for_timeout(800)
    await pg.evaluate("scrollTo(0, __haut('#et-1') - 160)"); await pg.wait_for_timeout(1200)
    f = Film(pg, cdp, 1280, 800); await f.debut(); await pg.mouse.move(700, 600); await pg.wait_for_timeout(600)
    for k in (2, 3, 4):
        await souris(pg, '#et-%d' % k); await pg.wait_for_timeout(1700)
    await pg.goto(FILL + '/calendrier/'); await pg.wait_for_timeout(900)
    y = await pg.evaluate("__haut('main label') - 330"); await glisse(pg, y, 1200); await pg.wait_for_timeout(400)
    for t in ('Vœux du maire', 'Bulletin d', 'Vacances d', 'Budget voté'):
        await souris(pg, "main label:visible:has-text('%s')" % t, pas=16); await pg.wait_for_timeout(650)
    await souris(pg, "main input[placeholder]:visible", 2, pas=16); await pg.keyboard.type('Fête du port', delay=60)
    await souris(pg, "main button:visible:has-text('Ajouter')", 2, pas=16); await pg.wait_for_timeout(1300)
    y = await pg.evaluate("scrollY + 380"); await glisse(pg, y, 1500); await pg.wait_for_timeout(2200)
    await f.fin('fi-fonct', 1280); await b.close()

SC = {k[3:] if k.startswith('pv_') else k: v for k, v in list(globals().items()) if k.startswith(('pv_', 'fi_'))}
async def main():
    async with async_playwright() as p:
        for n in sys.argv[1:] or SC:
            await SC[n](p)
if __name__ == "__main__": asyncio.run(main())
