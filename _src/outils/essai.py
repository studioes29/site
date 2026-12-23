"""Une page du site, seule, dans un dossier qui s'ouvre partout : pour montrer un essai sans le publier.
python3 _src/outils/essai.py /projets/mjc-la-marelle/ /chemin/dossier   (site servi sur le port 8772)
Le script parcourt la page (ordinateur, téléphone, menu ouvert), note chaque fichier demandé, le copie et rend les adresses relatives ;
les liens vers les autres pages mènent au site en ligne."""
import sys, os, re, shutil, asyncio
from playwright.async_api import async_playwright
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); URL, OUT = sys.argv[1], sys.argv[2]; B = 'http://localhost:8772'
vus = set()
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for W, H, m in ((1920, 1080, 0), (1440, 900, 0), (1000, 1000, 0), (390, 844, 1)):
            c = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2 if m else 1, is_mobile=bool(m), has_touch=bool(m)); p = await c.new_page()
            p.on('request', lambda r: vus.add(r.url[len(B):].split('?')[0]) if r.url.startswith(B) else None)
            await p.goto(B + URL, wait_until='load'); h = await p.evaluate('document.documentElement.scrollHeight')
            for y in range(0, h, 500): await p.evaluate('y=>window.scrollTo({top:y,behavior:"instant"})', y); await p.wait_for_timeout(150)
            await p.evaluate('window.scrollTo(0,0)'); await p.wait_for_timeout(400)
            try: await p.click('#burger, .burger, [aria-label*="enu"]', timeout=2500); await p.wait_for_timeout(1500)
            except Exception as e: print('menu', W, str(e)[:80])
            await c.close()
asyncio.run(main())
page = URL.lstrip('/') + 'index.html'; h = open(os.path.join(R, page), encoding='utf8').read()
for m in re.findall(r'(?:src|srcset|poster)="([^"]+)"', h):
    for x in m.split(','):
        x = x.strip().split(' ')[0]
        if x.startswith('/'): vus.add(x.split('?')[0])
def rel(s, css=''):
    s = re.sub(r'url\((["\']?)/(?!/)', lambda m: 'url(%s%s' % (m.group(1), css), s); return s
DOS = 'accueil|projets|p|f|h|metiers|m|og'
h = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>|<meta name="referrer"[^>]*>|<link rel="(?:manifest|icon|apple-touch-icon|canonical)"[^>]*>|<script type="application/ld\+json".*?</script>', '', h, flags=re.S)
h = re.sub(r'(<a\b[^>]*\shref=")/(?!/)', r'\1https://studioes.fr/', h); h = re.sub(r'((?:src|href|poster|srcset)=")/(?!/)', r'\1', h); h = re.sub(r'(,\s*)/(?=[a-z0-9])', r'\1', h); h = rel(h)
h = h.replace('<title>', '<meta name="claude:search" content="Essai d’une page projet du site studioes.fr : une brochure de saison culturelle présentée par une scène d’ouverture, un avant et après, la couverture, l’identité graphique, un film où les pages se tournent et une planche des livrables. Grandes feuilles claires et noires.">\n<title>', 1)
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT); open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(h); n = t = 0
for x in sorted(vus):
    f = os.path.join(R, x.lstrip('/'))
    if x.endswith('/') or not os.path.isfile(f) or x == '/' + page: continue
    d = os.path.join(OUT, x.lstrip('/')); os.makedirs(os.path.dirname(d), exist_ok=True)
    if f.endswith('.css'): s = open(f, encoding='utf8').read(); open(d, 'w', encoding='utf8').write(rel(s))
    elif f.endswith('.js'): s = open(f, encoding='utf8').read(); open(d, 'w', encoding='utf8').write(re.sub(r'''(["'`(])/(?=(?:%s)/)''' % DOS, r'\1', s))
    else: shutil.copy(f, d)
    n += 1; t += os.path.getsize(d)
print(n + 1, 'fichiers', t // 1024, 'Ko')
