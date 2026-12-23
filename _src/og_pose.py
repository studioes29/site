"""Pose l'image de partage de chaque page (og/<page>.jpg, faite par _src/og.py) dans ses balises. Lancé par _src/sitemap.py, donc à chaque construction.
Usage : python3 _src/og_pose.py"""
import os, re, glob, json, html
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(R, '_src/og.json'), encoding='utf8')); n = 0; sans = []
for f in glob.glob(os.path.join(R, '**/index.html'), recursive=True):
    rel = os.path.relpath(f, R)
    if rel.startswith(('_src', '.git')): continue
    h = open(f, encoding='utf8').read()
    if '<meta property="og:image" ' not in h: continue
    slug = 'accueil' if rel == 'index.html' else os.path.basename(os.path.dirname(rel))
    if slug == 'site': slug = os.path.basename(os.path.dirname(os.path.dirname(rel)))  # seconde entrée d'un projet
    if slug not in C or not os.path.exists(os.path.join(R, 'og', slug + '.jpg')): sans.append(rel); continue
    t = C[slug]; alt = html.escape((t[0] + (' : ' + t[1] if t[1] else '') + '. Studio ES').replace('Studio ES. Studio ES', 'Studio ES'), quote=True)
    u = 'https://studioes.fr/og/' + slug + '.jpg'
    m = h
    m = re.sub(r'\s*<meta property="og:image:(?:width|height|alt|type)" content="[^"]*">', '', m)
    m = re.sub(r'<meta property="og:image" content="[^"]*">', lambda _: '<meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">' % (u, alt), m, count=1)
    m = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda x: x.group(1) + u, m)
    m = re.sub(r'(<meta name="twitter:image:alt" content=")[^"]*', lambda x: x.group(1) + alt, m)
    # pour les vignettes de Google : la vraie photo de la page (sans texte), pas la carte de partage qui porte un titre
    page = 'https://studioes.fr/' + ('' if rel == 'index.html' else os.path.dirname(rel) + '/')
    vrais = []
    for i in t[2]:
        if i[0] in [v['url'].replace('https://studioes.fr', '') for v in vrais]: continue
        w, ht = Image.open(R + i[0]).size
        vrais.append({'@type': 'ImageObject', 'url': 'https://studioes.fr' + i[0], 'contentUrl': 'https://studioes.fr' + i[0], 'width': w, 'height': ht})
    m = re.sub(r'<script type="application/ld\+json" data-vignette>.*?</script>', '', m, flags=re.S)
    def ld(x):
        d = json.loads(x.group(1)); liste = d.get('@graph') or [d]
        for g in liste:
            if g.get('@type') in ('ProfessionalService', 'Service', 'CreativeWork'): g['image'] = [v['url'] for v in vrais]
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    m = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, m, flags=re.S)
    m = m.replace('</head>', '<script type="application/ld+json" data-vignette>' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', '@id': page + '#page', 'url': page, 'name': html.unescape(re.search(r'<title>([^<]+)', m).group(1)), 'primaryImageOfPage': vrais[0], 'image': vrais}, ensure_ascii=False) + '</script></head>', 1)
    # cartes à collectionner : la photo dit ce qu'elle montre ; le lien garde un nom court pour les lecteurs d'écran
    def carte(x):
        b = re.search(r'<b>(.*?)</b><span>(.*?)</span>', x.group(0), re.S)
        if not b or 'alt=""' not in x.group(0): return x.group(0)
        n1, n2 = (re.sub(r'<[^>]+>', '', y).replace('"', '&quot;').strip() for y in b.groups())
        c = x.group(0).replace('alt=""', 'alt="%s"' % (n1 + (' en concert, photo Studio ES' if n2 == 'Concert' else ', photo de festival, Studio ES' if n2 == 'Festival' else ' : ' + n2 + ', par Studio ES')), 1)
        return c if 'aria-label' in c else c.replace('<a class="rc"', '<a class="rc" aria-label="%s, %s"' % (n1, n2), 1)
    m = re.sub(r'<a class="rc"[^>]*>.*?</a>', carte, m, flags=re.S)
    if m != h: open(f, 'w', encoding='utf8').write(m)
    n += 1
print(n, 'images de partage posées', ('; sans image : ' + ', '.join(sans)) if sans else '')
