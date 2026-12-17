"""Études de cas : met les huit pages de projets/ à l'identité du site (feuilles beige et noir, en-tête, apparition).
Les pages sont statiques : ce script les retouche sur place (il peut être relancé sans effet de bord) et la mise en forme est dans projets/cas.css.
Usage : python3 _src/cas_refonte.py"""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 1
RUB = {'atrium': ('culture', 'Culture'), 'festin-d-mouettes': ('culture', 'Culture'), 'saisons-ellipse': ('culture', 'Culture'), 'mjc-la-marelle': ('culture', 'Culture'), 'la-soute': ('culture', 'Culture'),
       'fill': ('sites', 'Sites'), 'pierceval-tattoo': ('sites', 'Sites'), 'flouz': ('outils', 'Outils'), 'plateforme-interne': ('outils', 'Outils')}
for slug, (rub, nom) in RUB.items():
    f = os.path.join(R, 'projets', slug, 'index.html'); h = open(f, encoding='utf8').read()
    h = re.sub(r'<body[^>]*>', '<body class="c2">', h, count=1)
    h = re.sub(r'<link rel="stylesheet" href="/projets/cas\.css[^>]*>\n?', '', h)
    h = h.replace('</head>', '<link rel="stylesheet" href="/projets/cas.css?v=%d">\n</head>' % V, 1)
    # fil d'Ariane : la rubrique du site où le projet est présenté
    h = re.sub(r'(<p class="fil"><a href="/">Studio ES</a><span>/</span>)<a href="[^"]*">[^<]*</a>', r'\1<a href="/metiers/%s/">%s</a>' % (rub, nom), h, count=1)
    a, b = h.index('<main'), h.index('</main>')
    m = re.sub(r'(<section class="[^"]*?)\s+f-[nps]( f-s)?(?=")', r'\1', h[a:b])
    n = [0]; teinte = ['p']
    def cls(x):
        c = x.group(2).split()
        if 'fh' in c: t = 'f-n'
        elif 'bref' in c: t = 'f-p'; teinte[0] = 'p'
        elif 'vois' in c: t = 'f-%s f-s' % teinte[0]
        elif 'cqd' in c:
            # les supports produits sont toujours sur feuille noire : à la suite du dernier chapitre s'il est déjà noir
            t = 'f-n f-s' if teinte[0] == 'n' else 'f-n'; teinte[0] = 'n'
        else:
            n[0] += 1
            if n[0] == 1: t = 'f-p f-s'      # le premier chapitre partage la feuille du résumé
            else: teinte[0] = 'n' if teinte[0] == 'p' else 'p'; t = 'f-' + teinte[0]
        return '%s%s %s"' % (x.group(1), x.group(2), t)
    m = re.sub(r'(<section class=")([^"]+)"', cls, m)
    open(f, 'w', encoding='utf8').write(h[:a] + m + h[b:])
    print(slug, re.findall(r'<section class="([^"]+)"', m))
