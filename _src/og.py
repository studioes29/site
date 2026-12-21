"""Images de partage (1200 x 630) à l'identité du site, composées dans la page d'accueil réelle
(mêmes polices, même grain, mêmes cartes). Serveur local sur 8772 requis.
Usage : python3 _src/og.py <dossier de sortie> [essai]"""
import asyncio, sys, json, os, re, glob
from playwright.async_api import async_playwright
OUT = sys.argv[1]; ESSAI = len(sys.argv) > 2
METIERS = [('culture', 'La saison', 'avant la scène', '/metiers/culture/'), ('photographie', 'La scène', 'sur le vif', '/metiers/photographie/'),
           ('sites', 'Un site', 'sans le chantier', '/metiers/sites/'), ('outils', 'Un outil', 'à la place du tableur', '/metiers/outils/')]
JS = r"""([mode, t1, t2, cible, photo, paysage]) => {
  document.getElementById('og-x')?.remove();
  const clair = mode !== 'galerie';
  const o = document.createElement('div'); o.id = 'og-x';
  o.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#0c0c0c;padding:8px;box-sizing:border-box';
  const f = document.createElement('div');
  f.style.cssText = 'position:relative;height:100%;border-radius:30px;overflow:hidden;' + (clair
    ? 'background:url(/accueil/t_clair.webp) 0 0/1024px,#F1EBDF;background-blend-mode:multiply;color:#141414'
    : 'background:url(/accueil/t_sombre.webp) 0 0/1024px,#141414;background-blend-mode:screen;color:#F7F4EC');
  const logo = document.querySelector('.top svg, header svg').cloneNode(true);
  logo.style.cssText = 'position:absolute;left:56px;top:48px;width:26px;height:50px;color:inherit';
  const h = document.createElement('div');
  h.style.cssText = 'position:absolute;left:56px;bottom:52px;max-width:' + (paysage ? 470 : 640) + 'px;font:800 ' + (t1.length > 13 ? 78 : 104) + 'px/.9 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:-.055em';
  h.textContent = t1;
  if (t2) { const e = document.createElement('div'); e.style.cssText = 'margin-top:14px;font:italic 300 44px/1.1 "Urbanist",sans-serif;letter-spacing:-.01em'; e.textContent = t2; h.appendChild(e); }
  f.append(logo, h);
  if (mode === 'metier') {
    const c = document.querySelector('a.fiche[href="' + cible + '"]').cloneNode(true);
    c.removeAttribute('data-rv'); c.classList.add('vu');
    const bo = document.createElement('div'); bo.style.cssText = 'position:absolute;right:104px;top:0;bottom:0;width:300px;display:flex;align-items:center;transform:rotate(4deg)';
    c.style.cssText = 'position:relative;inset:auto;width:100%;margin:0;opacity:1;filter:none;transform:none;transition:none;animation:none;flex:none';
    c.querySelectorAll('img').forEach(i => { i.loading = 'eager'; i.classList.remove('flou'); i.style.filter = 'none'; i.style.opacity = 1; });
    c.querySelectorAll('[data-n]').forEach(e => { const n = +e.dataset.n; e.textContent = (n > 999 ? Math.floor(n / 1000) + '\u00a0' + String(n % 1000).padStart(3, '0') : n) + '\u00a0€'; });
    const src = document.querySelector('a.fiche[href="' + cible + '"]'), sec = src.closest('section'), par = src.parentElement;
    bo.className = sec.className; bo.style.cssText += ';background:none;padding:0;margin:0;border-radius:0;box-shadow:none;min-height:0;overflow:visible';
    const mi = document.createElement('div'); mi.className = par.className; mi.style.cssText = 'display:block;width:100%;margin:0;padding:0;overflow:visible;transform:none';
    mi.appendChild(c); bo.appendChild(mi); f.appendChild(bo);
  } else if (mode === 'galerie') {
    const i = new Image(); i.src = photo;
    i.style.cssText = 'position:absolute;right:' + (paysage ? 44 : 84) + 'px;top:50%;transform:translateY(-50%) rotate(' + (paysage ? 1.5 : 2.5) + 'deg);' + (paysage ? 'width:620px' : 'height:520px') + ';border-radius:22px;box-shadow:0 2px 3px rgba(0,0,0,.3),0 40px 60px -30px rgba(0,0,0,.9);outline:8px solid #F1EBDF;outline-offset:0';
    f.appendChild(i);
  }
  o.appendChild(f); document.body.appendChild(o);
  return Promise.all([...o.querySelectorAll('img')].map(i => i.decode ? i.decode().catch(() => {}) : 0));
}"""
async def m():
    os.makedirs(os.path.join(OUT, 'og'), exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        c = await b.new_context(viewport={'width': 1200, 'height': 630}, device_scale_factor=1)
        pg = await c.new_page(); await pg.goto('http://localhost:8772/'); await pg.wait_for_timeout(3500)
        async def tire(nom, args):
            await pg.evaluate(JS, args); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(OUT, nom), type='jpeg', quality=88)
        # accueil : la bannière elle-même, sans le menu ni le bouton
        await pg.add_style_tag(content='.burger,.onglet,.bulle,#ouvrir,.evite{display:none!important}')
        await pg.wait_for_timeout(300); await pg.screenshot(path=os.path.join(OUT, 'og.jpg'), type='jpeg', quality=88)
        for slug, t1, t2, cible in (METIERS[:1] if ESSAI else METIERS):
            await tire('og/%s.jpg' % slug, ['metier', t1, t2, cible, '', False])
        # reportages : nom de l'artiste et première photo, entière
        from PIL import Image
        racine = '/home/claude/site'
        for f in sorted(glob.glob(racine + '/*/index.html')):
            slug = f.split('/')[-2]; h = open(f, encoding='utf8').read()
            if 'location.replace' in h[:3000] or not os.path.exists('%s/p/%s-1.jpg' % (racine, slug)): continue
            mm = re.search(r'property="og:image" content="https://studioes\.fr/(p/[^"]+\.jpg|og/[^"]+\.jpg)"', h)
            if not mm: continue
            ph = re.search(r'<!-- og-photo:(p/[^ ]+) -->', h); ph = ph.group(1) if ph else (mm.group(1) if mm.group(1).startswith('p/') else 'p/%s-1.jpg' % slug)
            t = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S); nom = re.sub(r'<[^>]+>', ' ', t.group(1)).strip() if t else slug
            nom = re.sub(r'\s+', ' ', nom)
            w, hh = Image.open(os.path.join(racine, ph)).size
            if ESSAI and slug not in ('la-fouine', 'helena'): continue
            await tire('og/%s.jpg' % slug, ['galerie', nom, '', '', '/' + ph, w > hh])
        await b.close()
asyncio.run(m())
