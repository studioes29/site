"""Génère studioes.fr : accueil portfolio, pages métiers (photographie, web, graphisme) et réalisations.
Usage : python3 build.py <PREFIXE_ASSETS> <DOSSIER_SORTIE> <robots>
Feuille de style : la source lisible est _src/s.css ; /s.css en est la version minifiée, à refaire après chaque modification :
npx lightningcss-cli@1 --minify _src/s.css -o s.css (puis incrémenter ?v= dans tpl.html)."""
import re, sys, os, json
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(D)
P, OUT, ROBOTS = sys.argv[1], sys.argv[2], sys.argv[3]
T = open(os.path.join(D, 'tpl.html'), encoding='utf8').read().replace('{P}', P)
B = open(os.path.join(D, 'blocs.html'), encoding='utf8').read()
HOME = open(os.path.join(D, 'home.html'), encoding='utf8').read()
def sect(id, src=None):
    m = re.search(r'<section class="sec[^"]*" id="%s"[^>]*>.*?\n</section>' % id, src or (T + '\n' + B), re.S); return m.group(0)
def ar(): return '<span class="ar"><svg class="i"><use href="#ar"/></svg></span>'

# ---------- galeries de graphisme (même visionneuse que les reportages) ----------
GRAPH = [
    ('affiches', 'Affiches', 'camp', ['affiches-2', 'affiches-4', 'affiches-6', 'affiches-8', 'affiches-10', 'affiches-12', 'affiches-14', 'affiches-15', 'affiches-16']),
]
RAT = {}
for _, _, _, L in GRAPH:
    for n in L:
        w, h = Image.open(os.path.join(RACINE, 'p/t/%s.webp' % n)).size; RAT[n] = round(w / h, 3)
open(os.path.join(OUT, 'graph.js'), 'w', encoding='utf8').write('window.GRAPH=%s;Object.assign(window.RAT=window.RAT||{},%s);' % (
    json.dumps([{'id': i, 't': t, 'k': k, 'ph': L} for i, t, k, L in GRAPH], ensure_ascii=False), json.dumps(RAT)))
T = T.replace('<script src="%sapp.js' % P, '<script src="%sgraph.js?v=1"></script>\n<script src="%sapp.js' % (P, P))

def taille(chemin):
    try:
        w, h = Image.open(os.path.join(RACINE, chemin.lstrip('/'))).size; return w, h
    except Exception: return 800, 600

# ---------- les réalisations : une seule liste, plusieurs étiquettes ----------
# (titre, lien ou galerie, image, étiquettes, ligne)
TR = [
    ('Pierceval Tattoo', '/projets/pierceval-tattoo/', '/projets/pierceval-tattoo/img/cover-800.webp', 'web graph', 'Site, réservation en ligne et carte cadeau'),
    ('Matmatah', '#r=matmatah', '/p/t/matmatah-10.webp', 'photo', 'Concert'),
    ('La Soute', '/projets/la-soute/', '/projets/la-soute/img/cover-800.webp', 'web graph photo', 'Identité, saison culturelle et site'),
    ('Les Petites Folies', '#r=pub-petites-folies', '/p/t/pub-petites-folies-1.webp', 'photo', 'Festival'),
    ('MJC La Marelle', '/projets/mjc-la-marelle/', '/projets/mjc-la-marelle/img/cover-800.webp', 'graph', 'Saison culturelle 26/27'),
    ('L’Ellipse', '/projets/ellipse-saison-septembre-decembre-2026/', '/projets/ellipse-saison-septembre-decembre-2026/img/cover-800.webp', 'graph', 'Saison septembre-décembre 2026'),
    ('L’Ellipse', '/projets/ellipse-saison-2025-2026/', '/projets/ellipse-saison-2025-2026/img/cover-800.webp', 'graph', 'Saison 2025-2026'),
    ('L’Ellipse', '/projets/ellipse-saison-2024-2025/', '/projets/ellipse-saison-2024-2025/img/cover-800.webp', 'graph', 'Saison 2024-2025'),
    ('L’Ellipse', '/projets/ellipse-saison-2023-2024/', '/projets/ellipse-saison-2023-2024/img/cover-800.webp', 'graph', 'Saison 2023-2024'),
    ('Campagnes de recrutement', '/projets/campagnes-de-recrutement/', '/projets/campagnes-de-recrutement/img/cover-800.webp', 'graph', 'Campagne, recrutement'),
    ('Budget participatif', '/projets/budget-participatif/', '/projets/budget-participatif/img/cover-800.webp', 'graph', 'Campagne, participation citoyenne'),
    ('Objectif zéro plastique', '/projets/objectif-zero-plastique/', '/projets/objectif-zero-plastique/img/cover-800.webp', 'graph', 'Campagne, environnement'),
    ('Don d’organes et de sang', '/projets/don-d-organes/', '/projets/don-d-organes/img/cover-800.webp', 'graph', 'Campagne, sensibilisation'),
    ('Été sportif', '/projets/ete-sportif/', '/projets/ete-sportif/img/cover-800.webp', 'graph', 'Campagne, animations sportives'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2026/', '/projets/festin-d-mouettes-2026/img/cover-800.webp', 'graph', 'Festival, édition 2026'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2025/', '/projets/festin-d-mouettes-2025/img/cover-800.webp', 'graph', 'Festival, édition 2025'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2024/', '/projets/festin-d-mouettes-2024/img/cover-800.webp', 'graph', 'Festival, édition 2024'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2023/', '/projets/festin-d-mouettes-2023/img/cover-800.webp', 'graph', 'Festival, édition 2023'),
    ('Vœux 2025', '/projets/voeux-2025/', '/projets/voeux-2025/img/cover-800.webp', 'graph', 'Campagne, vœux'),
    ('Boucherie Les Fistons', '/projets/boucherie-les-fistons/', '/projets/boucherie-les-fistons/img/cover-800.webp', 'graph', 'Campagne, commerce'),
    ('Académie des sports', '/projets/academie-des-sports/', '/projets/academie-des-sports/img/cover-800.webp', 'graph', 'Identité et campagne'),
    ('Inauguration', '#r=inauguration', '/p/t/inaug-digue-7.webp', 'photo', 'Événementiel et institutions'),
    ('FL Auto', '/projets/fl-auto/', '/projets/fl-auto/img/cover-800.webp', 'graph photo', 'Identité, signalétique et reportage'),
    ('flouz.', '/projets/flouz/', '/projets/flouz/img/cover-800.webp', 'web graph', 'Application de budget'),
    ('Plateforme interne', '/projets/plateforme-interne/', '/projets/plateforme-interne/img/cover-800.webp', 'web', 'Outil de gestion d’un cabinet de conseil'),
    ('Fill', '/projets/fill/', '/projets/fill/img/cover-800.webp', 'web graph', 'Marque, site et simulateur'),
    ('Philippe Katerine', '#r=philippe-katerine', '/p/t/philippe-katerine-2.webp', 'photo', 'Concert'),
    ('Identités visuelles', '#r=identites', '/p/t/maison-ble-1.webp', 'graph', 'Logotypes, univers et déclinaisons'),
    ('Christopher Poupon', '/projets/christopher-poupon/', '/projets/christopher-poupon/img/cover-800.webp', 'graph', 'Identité visuelle'),
    ('Maison Blé', '/projets/maison-ble/', '/projets/maison-ble/img/cover-800.webp', 'graph', 'Identité visuelle'),
    ('Crèche Océane', '/projets/creche-oceane/', '/projets/creche-oceane/img/cover-800.webp', 'graph', 'Identité et signalétique'),
    ('Laureen Boudigou', '/projets/laureen-boudigou/', '/projets/laureen-boudigou/img/cover-800.webp', 'graph', 'Identité visuelle'),
    ('Molan Move', '/projets/molan-move/', '/projets/molan-move/img/cover-800.webp', 'graph', 'Identité visuelle'),
    ('Élodie Viconte', '/projets/elodie-viconte/', '/projets/elodie-viconte/img/cover-800.webp', 'graph', 'Identité visuelle'),
    ('Mam’our et merveilles', '/projets/mam-our-et-merveilles/', '/projets/mam-our-et-merveilles/img/cover-800.webp', 'graph', 'Identité et réseaux sociaux'),
    ('Le Chant de l’Eucalyptus', '#r=pub-eucalyptus', '/p/t/pub-eucalyptus-1.webp', 'photo', 'Festival'),
    ('FL Auto, l’atelier', '#r=fl-auto-photo', '/p/t/fl-auto-photo-1.webp', 'photo', 'Portraits et métiers'),
    ('Cérémonie des vœux', '#r=voeux-ph', '/p/t/voeux-ph-1.webp', 'photo', 'Événementiel et institutions'),
    ('Affiches', '#r=affiches', '/p/t/affiches-6.webp', 'graph', 'Expositions, spectacles, événements'),
    ('Fatal Bazooka', '#r=fatal-bazooka', '/p/t/fatal-bazooka-1.webp', 'photo', 'Concert'),
    ('Forum des associations', '#r=forum-asso', '/p/t/forum-asso-11.webp', 'photo', 'Événementiel et institutions'),
    ('Danakil', '#r=danakil', '/p/t/danakil-8.webp', 'photo', 'Concert'),
    ('Festidreuz', '#r=pub-festidreuz', '/p/t/pub-festidreuz-1.webp', 'photo', 'Festival'),
]
# refonte 2027 : seuls les projets des quatre services restent publiés
GARDE = ('Pierceval Tattoo', 'Matmatah', 'La Soute', 'Les Petites Folies', 'MJC La Marelle', 'L’Ellipse', 'Fest’in d’mouettes', 'flouz.', 'Plateforme interne', 'Fill',
         'Philippe Katerine', 'Le Chant de l’Eucalyptus', 'Affiches', 'Fatal Bazooka', 'Danakil', 'Festidreuz')
TR = [t for t in TR if t[0] in GARDE]
NOM = {'photo': 'Photographie', 'web': 'Web', 'graph': 'Graphisme'}
def tuile(t, cls='', n=0):
    """Carte nuancier : l'image cadrée sur une puce claire, l'étiquette dessous avec les pastilles de discipline."""
    titre, lien, img, tags, ligne = t
    w, h = taille(img)
    g = lien[3:] if lien.startswith('#r=') else ''
    T = tags.split()
    lab = ''.join('<em class="k-%s">%s</em>' % (x, NOM[x]) for x in T)
    href = '/%s/' % g if g else lien
    # ce que la carte ouvre, dit avant le clic : une galerie (visionneuse) ou une page d'étude de cas
    badge = '<span class="nu-b">%s</span>' % (('Reportage' if T[0] == 'photo' else 'Galerie') if g else 'Étude de cas')
    return ('<a class="nu nu-%s%s%s" href="%s"%s data-t="%s"><span class="nu-i"><img src="%s" alt="%s, %s" loading="lazy" decoding="async" width="%d" height="%d">%s</span>'
            '<span class="nu-l"><b>%s</b><span>%s</span><small>%s</small></span></a>') % (
        T[0], ' nu-x' if len(T) > 1 else '', cls, href, ' data-r="%s"' % g if g else '', tags, img, titre, ligne[0].lower() + ligne[1:], w, h, badge, titre, ligne, lab)

SEL = ['Genezio', 'Pierceval Tattoo', 'Les Petites Folies', 'La Soute', 'flouz.', 'L’Ellipse', 'Matmatah', 'MJC La Marelle']
# la première carte reçoit la photographie de la bannière : au défilement, la scène se rétracte exactement à sa place
SCENE = ('Genezio', '#r=genezio', '/h/scene-900.webp', 'photo', 'Concert')
carte = tuile(SCENE, ' nu-scene')
# la carte reçoit exactement les mêmes fichiers que la scène plein écran (déjà en cache) : aucun changement d'image à l'arrivée
carte = re.sub(r'<img src="/h/scene-900.webp"([^>]*?) loading="lazy"', r'<picture><img src="/h/scene-1536.webp"\1', carte).replace('</span><span class="nu-l">', '</span><span class="nu-l">', 1)
carte = carte.replace('height="1200"></span>', 'height="1200"></picture></span>', 1)
selection = carte + ''.join(tuile(next(t for t in TR if t[0] == n), ' nu-1' if n == 'MJC La Marelle' else '') for n in SEL[1:])
# chaque carte connaît son rang : à l'arrivée de la photographie, les autres projets se posent autour d'elle, l'un après l'autre
_i = iter(range(100))
selection = re.sub(r'<a class="nu ', lambda m: '<a style="--i:%d" class="nu ' % next(_i), selection)
HOME = HOME.replace('{SELECTION}', selection)
# l'animation démarre avant le premier affichage, sauf si le visiteur a demandé moins de mouvement
HOME = HOME.replace('<section class="hero sx" id="hx" data-dark aria-labelledby="h1">', '<section class="hero sx" id="hx" data-dark aria-labelledby="h1"><script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches){var s=document.currentScript.parentNode;s.classList.add("vol");setTimeout(function(){if(!s.dataset.m)s.classList.remove("vol")},2500)}</script>')


# ---------- images adaptées à l'écran : chaque grande image reçoit une version plus légère, le navigateur choisit ----------
_VAR = {}
def _variante(src, largeur):
    """Version WebP de `largeur` px à côté de l'original (créée une fois), ou None."""
    f = os.path.join(RACINE, src.lstrip('/'))
    base, ext = os.path.splitext(src)
    if base.endswith('-800'): base = base[:-4]
    v = '%s-%d.webp' % (base, largeur)
    fv = os.path.join(RACINE, v.lstrip('/'))
    if not os.path.exists(fv):
        try:
            im = Image.open(f)
            if im.width <= largeur * 1.15: return None
            im = im.convert('RGB') if im.mode not in ('RGB', 'RGBA') else im
            im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS).save(fv, 'WEBP', quality=80, method=6)
        except Exception: return None
    return v
def _taille_aff(ctx, defaut):
    """Largeur d'affichage selon le conteneur (mesurée sur ordinateur et téléphone)."""
    if 'class="ta ta1' in ctx: return '(max-width:860px) 90vw, 40vw'
    if 'class="ta ' in ctx: return '(max-width:860px) 45vw, 32vw'
    if 'class="pk ak' in ctx: return '(max-width:860px) 62vw, 22vw'
    if 'class="nu ' in ctx: return '(max-width:860px) 72vw, 45vw' if ' nu-x' in ctx.split('>')[0] else '(max-width:860px) 72vw, 22vw'
    return defaut
def _srcset(m, h=''):
    tag, src = m.group(0), m.group(1)
    a = h.rfind('<a ', 0, m.start()); ctx = h[a:m.start()] if a >= 0 and '</a>' not in h[a:m.start()] else ''
    if 'class="rc' in ctx: return tag
    if 'srcset=' in tag or 'fetchpriority=' in tag or src.startswith('/h/'): return tag  # /h/ : la bannière, intouchable
    f = os.path.join(RACINE, src.lstrip('/'))
    if not os.path.exists(f): return tag
    if src.startswith('/p/') and src.endswith('.jpg') and os.path.exists(os.path.join(RACINE, 'p/t/%s.webp' % src[3:-4])):
        w = _VAR.setdefault(src, Image.open(f).width)
        jeu, sizes = '/p/t/%s.webp 640w, %s %dw' % (src[3:-4], src, w), _taille_aff(ctx, '(max-width:860px) 62vw, 32vw')
    else:
        w = _VAR.setdefault(src, Image.open(f).width)
        if w < 760: return tag
        pts = [(x, _variante(src, x)) for x in ((480,) if w <= 900 else (800,))]
        pts = [(x, v) for x, v in pts if v]
        if not pts: return tag
        jeu = ', '.join('%s %dw' % (v, x) for x, v in pts) + ', %s %dw' % (src, w)
        sizes = _taille_aff(ctx, '(max-width:860px) 72vw, 32vw' if w <= 900 else '(max-width:860px) 92vw, 50vw')
    return tag.replace(' src="%s"' % src, ' src="%s" srcset="%s" sizes="%s"' % (src, jeu, sizes), 1)
def adapte(h): return re.sub(r'<img [^>]*?src="(/[^"]+\.(?:jpg|webp))"[^>]*>', lambda m: _srcset(m, h), h)

BLACKWEEK = ()
HEAD_END = T.index('<main id="haut">'); FOOT = T.index('</main>')
def page(path, title, desc, canon, main, home=False, ld='', og=''):
    main = re.sub(r'<p class="pt">.*?</p>', '', main, flags=re.S)  # refonte 2027 : plus de pré-titre numéroté au-dessus des titres de rubrique
    h = T[:HEAD_END] + '<main id="haut">\n' + main + '\n' + T[FOOT:]
    h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc, h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + canon, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + canon, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, h)
    if og: h = h.replace('content="https://studioes.fr/og.jpg"', 'content="https://studioes.fr/' + og + '"')
    h = h.replace('<meta name="robots" content="noindex">', '<meta name="robots" content="%s">' % ROBOTS)
    h = h.replace('<a class="evite" href="#selection">', '<a class="evite" href="#h1">')
    if not home:
        h = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + ld + '</script>' if ld else '', h, count=1, flags=re.S)
    # la rubrique courante est signalée dans le menu
    if path: h = h.replace('<a href="/%s/">' % path, '<a aria-current="page" href="/%s/">' % path)
    # bandeau Black Week : seulement sur l'accueil, les offres et la photographie
    if path in BLACKWEEK: h = h.replace('</body>', '<script src="/blackweek.js?v=9" defer></script>\n</body>', 1)
    h = adapte(h)
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(h)

page('', 'Studio ES · Saisons culturelles, photographie, sites et outils', 'Une agence, sans les délais d’agence : saisons culturelles, photographie de concerts et de festivals, sites et outils, conçus et produits en Bretagne.', 'https://studioes.fr/', HOME + '\n' + sect('contact'), True)
exec(open(os.path.join(D, 'accueil.py'), encoding='utf8').read())  # accueil 2027 : remplace la page générée ci-dessus

contact = sect('contact')
def nettoie(s):
    s = re.sub(r'<div class="qui rv">.*?</div></div>\s*', '', s, count=1, flags=re.S)
    s = re.sub(r'<div class="sec-t rv">.*?</div>\s*', '', s, count=1, flags=re.S)
    return s
contact_p = nettoie(contact).replace('<div class="ct">', '<div class="sec-t rv"><h2 class="d" id="t-ct">Contact<span class="it">Votre projet, chiffré sous 48 heures</span></h2><p class="lead">Réponse sous 48 h, devis gratuit et sans engagement.</p></div>\n    <div class="ct">', 1)
exec(open(os.path.join(D, 'metiers.py'), encoding='utf8').read())
# cartes rares : les gros artistes, en carte rare partout où ils apparaissent (même liste dans app.js et sur l'accueil)
RARES_ART = {'helena', 'franglish', 'rimk', 'la-fouine', 'philippe-katerine', 'gael-faye'}
exec(open(os.path.join(D, 'reportages.py'), encoding='utf8').read())
exec(open(os.path.join(D, 'refonte.py'), encoding='utf8').read())
exec(open(os.path.join(D, 'etudes.py'), encoding='utf8').read())
exec(open(os.path.join(D, 'conditions.py'), encoding='utf8').read())

# ---------- Réalisations : toutes disciplines, plusieurs étiquettes par projet ----------
n = {k: sum(1 for t in TR if k in t[3].split()) for k in NOM}
rl = entete('Réalisations', 'Réalisations', 'Toutes disciplines.', 'Reportages, sites, identités, campagnes et éditions. Un projet qui mêle plusieurs disciplines se retrouve dans chacune.', ' u-noir mh-rl', FG('Portfolio', 'left:-2vw;bottom:-.2em', 'o'), '', '', True) + '''
<section class="sec feuille rl-f u-papier" id="travaux-tous" aria-label="Réalisations">
  <div class="w">
    <div class="chips rv" data-filtre role="group" aria-label="Filtrer les réalisations"><button type="button" aria-pressed="true" data-f="">Tout<small>%d</small></button>%s</div>
  </div>
  <div class="nu-g rl-g" data-grp aria-label="Réalisations">%s</div>
  <div class="dots" aria-hidden="true"></div>
</section>
''' % (len(TR), ''.join('<button type="button" aria-pressed="false" data-f="%s">%s<small>%d</small></button>' % (k, NOM[k], n[k]) for k in NOM), ''.join(tuile(t) for t in TR).replace(' loading="lazy" decoding="async"', ' fetchpriority="high" decoding="async"', 1)) + contact_p
page('realisations', 'Réalisations : photo, web et design graphique · Studio ES', 'Portfolio de Studio ES : reportages photo, sites et applications, identités, campagnes et éditions, en Bretagne.', 'https://studioes.fr/realisations/', rl, ld=LD('Réalisations', 'https://studioes.fr/realisations/', 'Portfolio photographie, web et design graphique'))
exec(open(os.path.join(D, 'voisins.py'), encoding='utf8').read())
# sécurité : CSP par empreintes et politique de référent, sur les pages générées uniquement
import subprocess
subprocess.run([sys.executable, os.path.join(D, 'securite.py')] + [os.path.join(OUT, x, 'index.html') for x in ('',) + REFONTE_PAGES + tuple(i for i, _ in RP_PAGES)], check=True)
print('ok')
