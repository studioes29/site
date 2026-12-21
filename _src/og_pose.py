"""Pose l'image de partage de chaque page (og/<page>.jpg, faite par _src/og.py) dans ses balises. Lancé par _src/sitemap.py, donc à chaque construction.
Usage : python3 _src/og_pose.py"""
import os, re, glob, json, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(R, '_src/og.json'), encoding='utf8')); n = 0; sans = []
for f in glob.glob(os.path.join(R, '**/index.html'), recursive=True):
    rel = os.path.relpath(f, R)
    if rel.startswith(('_src', '.git')): continue
    h = open(f, encoding='utf8').read()
    if '<meta property="og:image" ' not in h: continue
    slug = 'accueil' if rel == 'index.html' else os.path.basename(os.path.dirname(rel))
    if slug not in C or not os.path.exists(os.path.join(R, 'og', slug + '.jpg')): sans.append(rel); continue
    t = C[slug]; alt = html.escape((t[0] + (' : ' + t[1] if t[1] else '') + '. Studio ES').replace('Studio ES. Studio ES', 'Studio ES'), quote=True)
    u = 'https://studioes.fr/og/' + slug + '.jpg'
    m = h
    m = re.sub(r'\s*<meta property="og:image:(?:width|height|alt|type)" content="[^"]*">', '', m)
    m = re.sub(r'<meta property="og:image" content="[^"]*">', lambda _: '<meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">' % (u, alt), m, count=1)
    m = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda x: x.group(1) + u, m)
    m = re.sub(r'(<meta name="twitter:image:alt" content=")[^"]*', lambda x: x.group(1) + alt, m)
    if m != h: open(f, 'w', encoding='utf8').write(m)
    n += 1
print(n, 'images de partage posées', ('; sans image : ' + ', '.join(sans)) if sans else '')
