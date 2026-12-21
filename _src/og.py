"""Images de partage 1200 x 630 : une carte à collectionner du site, à l'horizontale.
Cadre papier, une image dominante et des images étroites, le nom dans l'encoche. Serveur local sur 8772 requis.
Usage : python3 _src/og.py <dossier de sortie> [slug ...]"""
import asyncio, sys, os, json
from playwright.async_api import async_playwright
OUT = sys.argv[1]; SEULS = sys.argv[2:]
# slug : (titre, seconde ligne, [(image, largeur relative, cadrage)])
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'og.json'), encoding='utf8'))
PAGE = r"""(d) => {
  const [t1, t2, im] = d, R = 26, G = 9, B = 16;
  document.body.innerHTML = ''; document.documentElement.style.cssText = 'overflow:hidden';
  document.body.style.cssText = 'margin:0;width:1200px;height:630px;overflow:hidden;background:url(/accueil/t_doux.webp) 0 0/1024px,#F1EBDF;background-blend-mode:multiply;position:relative';
  const pap = 'background:url(/accueil/t_doux.webp) 0 0/1024px fixed,#F1EBDF;background-blend-mode:multiply;';
  const r = document.createElement('div'); r.style.cssText = `position:absolute;inset:${B}px;display:flex;gap:${G}px`;
  r.innerHTML = im.map(([s, w, p, z]) => `<div style="flex:${w} 1 0;min-width:0;border-radius:${R}px;overflow:hidden"><img src="${s}" style="width:100%;height:100%;object-fit:cover;object-position:${p};display:block${z ? `;transform:scale(${z});transform-origin:${p}` : ''}"></div>`).join('');
  const long = t1.length;
  const px = long > 24 ? 62 : long > 17 ? 76 : long > 11 ? 92 : 112;
  const n = document.createElement('div');
  n.style.cssText = `position:absolute;left:0;bottom:0;padding:30px 40px 34px 44px;border-radius:0 34px 0 0;${pap}color:#141414;font:800 ${px}px/.9 "Bricolage Grotesque",sans-serif;letter-spacing:-.058em;white-space:nowrap`;
  n.innerHTML = `<div>${t1}</div>` + (t2 ? `<div style="margin-top:12px;font:italic 300 40px/1.05 Urbanist,sans-serif;letter-spacing:-.015em">${t2}</div>` : '');
  const l = document.createElement('div');
  l.style.cssText = `position:absolute;right:0;top:0;padding:22px 24px 18px 22px;border-radius:0 0 0 30px;${pap}color:#141414`;
  l.innerHTML = '<svg viewBox="102 58 96 184" width="38" height="73" style="display:block"><rect x="103.67" y="60" width="92.65" height="179.98" fill="none" stroke="currentColor" stroke-width="2.4"/>' + window.__mg + '</svg>';
  document.body.append(r, n, l);
  // pas de languette : si l'encoche s'arrête près du bord d'une image, elle prend toute sa largeur et l'image s'arrête au-dessus
  const nb = n.getBoundingClientRect(); let plein = false;
  [...r.children].forEach(c => { const q = c.getBoundingClientRect(); const reste = q.right - nb.right;
    if (reste > -30 && reste < 96 && q.left < nb.right) { plein = true; n.style.width = q.right + 0 + 'px'; n.style.boxSizing = 'border-box'; n.style.borderRadius = 0; }
  });
  if (plein) { const h = n.getBoundingClientRect(); [...r.children].forEach(c => { if (c.getBoundingClientRect().right <= h.right + 1) c.style.marginBottom = (h.height - B) + 'px'; }); }
  // raccords arrondis entre l'encoche et l'image
  const coin = (x, y, at) => { const c = document.createElement('i'); c.style.cssText = `position:absolute;left:${x}px;top:${y}px;width:${R}px;height:${R}px;${pap}-webkit-mask:radial-gradient(circle at ${at},transparent ${R - .5}px,#000 ${R}px)`; document.body.append(c); };
  const N = n.getBoundingClientRect(), L = l.getBoundingClientRect();
  if (!plein) { coin(B, N.top - R, '100% 0'); coin(N.right, 630 - B - R, '100% 0'); }
  coin(L.left - R, B, '0 100%'); coin(1200 - B - R, L.bottom, '0 100%');
  return Promise.all([...document.images].map(i => i.decode().catch(() => i.src))).then(a => a.filter(Boolean)).then(a => [a, Math.round(N.width)]);
}"""
async def m():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 630}, device_scale_factor=1)
        await pg.goto('http://localhost:8772/', wait_until='load'); await pg.wait_for_timeout(1500)
        await pg.evaluate("""async()=>{window.__mg=document.querySelector('polygon.mg').outerHTML.replace('<polygon','<polygon fill="currentColor"');
          const f=[...document.fonts].filter(x=>/Bricolage|Urbanist/.test(x.family));await Promise.all(f.map(x=>x.load()));
          document.querySelectorAll('style,link[rel=stylesheet],script').forEach(e=>e.remove());
          const s=document.createElement('style');s.textContent=`@font-face{font-family:"Bricolage Grotesque";font-weight:200 800;src:url(/f/br.woff2)}@font-face{font-family:Urbanist;font-style:italic;font-weight:100 900;src:url(/f/ur-i.woff2)}`;document.head.append(s);
          await Promise.all([document.fonts.load('800 90px "Bricolage Grotesque"'),document.fonts.load('italic 300 40px Urbanist')])}""")
        for slug, d in C.items():
            if SEULS and slug not in SEULS: continue
            print(slug, await pg.evaluate(PAGE, d)); await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(OUT, slug + '.jpg'), type='jpeg', quality=90)
        await b.close()
asyncio.run(m())
