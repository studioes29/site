# ---------- Études de cas : le socle commun (en-tête, menu, feuilles beige et noir, cartes à encoches, contact) ----------
# Lancé par build.py après refonte.py (mêmes fonctions : page, AG, contact_r, ar). Les contenus viennent des anciennes pages,
# figées dans _src/cas_src/<slug>.html : ce script ne fait que les lire et les remettre en page.
# ETUDES : projets déjà passés au nouveau gabarit (essai sur Atrium d'abord, les autres après validation).
import html as _h

ETUDES = ['atrium', 'ellipse-saison-septembre-decembre-2026', 'ellipse-saison-2025-2026', 'festin-d-mouettes-2026', 'festin-d-mouettes-2025', 'mjc-la-marelle', 'la-soute', 'fill', 'pierceval-tattoo', 'flouz', 'plateforme-interne']
_RUB = {'culture': ('Culture', 'Votre saison, chiffrée sous 48 heures', 'Design graphique'), 'sites': ('Sites', 'Votre site, chiffré sous 48 heures', ''),
        'outils': ('Outils', 'Votre outil, chiffré sous 48 heures', '')}

def _t(s):  # texte brut d'un fragment
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()
def _attr(tag, a):
    m = re.search(r'\b%s="([^"]*)"' % a, tag); return m.group(1) if m else ''
def _abs(slug, src):
    return src if src.startswith('/') else '/projets/%s/%s' % (slug, src)

def _lit(slug):
    h = open(os.path.join(D, 'cas_src', slug + '.html'), encoding='utf8').read()
    m = h[h.index('<main'):h.index('</main>')]
    d = {'slug': slug}
    d['title'] = re.search(r'<title>(.*?)</title>', h, re.S).group(1)
    d['desc'] = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S); d['ld'] = ld.group(1) if ld else ''
    fh = re.search(r'<section class="fh.*?</section>', m, re.S).group(0)
    rub = re.search(r'<p class="fil">.*?<a href="/metiers/([a-z]+)/">', fh, re.S); d['rub'] = rub.group(1) if rub else 'culture'
    t = re.search(r'<h1[^>]*>(.*?)<span class="se">(.*?)</span></h1>', fh, re.S); d['nom'], d['se'] = _t(t.group(1)), _t(t.group(2)).rstrip('.')
    d['k'] = [_t(x) for x in re.findall(r'<div class="k">(.*?)</div>', fh, re.S)[0].split('</span>') if _t(x)] if '<div class="k">' in fh else []
    d['meta'] = [(_t(a), _t(b)) for a, b in re.findall(r'<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>', re.search(r'<dl class="meta">.*?</dl>', fh, re.S).group(0), re.S)]
    im = re.search(r'<img [^>]*>', fh).group(0)
    d['cover'] = (_abs(slug, _attr(im, 'src')), _attr(im, 'alt'))
    br = re.search(r'<section class="bref.*?</section>', m, re.S)
    d['bref'] = [(_t(a), _t(b)) for a, b in re.findall(r'<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>', br.group(0), re.S)] if br else []
    d['ch'] = []
    # chapitres : sections ch, et les sections particulières (carte cadeau, écrans sur téléphone) qui ont un titre
    for s in re.findall(r'<section class="(?:ch|w|mob)[ "].*?</section>', m, re.S):
        t = re.search(r'<h2[^>]*>(.*?)(?:<span class="se">(.*?)</span>)?</h2>', s, re.S)
        if not t: continue
        ps = [x.strip() for x in re.findall(r'<p>(.*?)</p>', s, re.S)]
        ims = []
        for x in re.finditer(r'(<div class="phn">)?(<img [^>]*>)', s):
            i = x.group(2); ims.append((_abs(slug, _attr(i, 'src')), _attr(i, 'class') + (' tel' if x.group(1) else ''), _attr(i, 'width'), _attr(i, 'height'), _attr(i, 'alt')))
        li = [(_t(b), _t(x)) for b, x in re.findall(r'<li><b>(.*?)</b><span>(.*?)</span></li>', s, re.S)]
        d['ch'].append((_t(t.group(1)).rstrip(','), _t(t.group(2) or ''), ps, ims, li))
    cq = re.search(r'<section class="cqd.*?</section>', m, re.S)
    d['sup'] = [(_abs(slug, _attr(f, 'src')), _t(b), _t(sp)) for f, b, sp in re.findall(r'<figure>(<img [^>]*>)<figcaption><b>(.*?)</b><span>(.*?)</span></figcaption></figure>', cq.group(0), re.S)] if cq else []
    vo = re.search(r'<section class="vois.*?</section>', m, re.S)
    d['vois'] = [(l, _abs(slug, i), _t(b), _t(sp)) for l, i, b, sp in re.findall(r'<a href="([^"]+)"><img src="([^"]+)"[^>]*><span><b>(.*?)</b><span>(.*?)</span></span></a>', vo.group(0), re.S)] if vo else []
    return d

# films des sites et outils : nav = navigateur (1280 × 800), tel = téléphone (390 × 844) ; le texte alternatif dit ce qu'on voit
MOTION = {'pierceval-tattoo': {
    'Du papier': [('nav', 'accueil', 'La page d’accueil défile de l’en-tête jusqu’aux deux métiers du studio, que le curseur survole')],
    'Réserver': [('nav', 'rdv', 'Une demande de piercing complète : prestation, bijou, jour et créneau, coordonnées, récapitulatif puis envoi')],
    'Une galerie': [('nav', 'galerie', 'Les filtres de la galerie, puis une pièce ouverte en grand et parcourue au clavier'),
                    ('tel', 'galerie-m', 'La galerie sur téléphone : filtres, défilement et ouverture d’une pièce')],
    'La carte cadeau': [('nav', 'cadeau', 'Le choix du montant, la carte qui se remplit au fil de la saisie, puis la carte prête à télécharger'),
                        ('tel', 'verif', 'Au comptoir : un numéro de carte valable, puis une carte déjà utilisée')],
    'Après': [('nav', 'soins', 'Le suivi de cicatrisation change de conseils selon la prestation et la date de la séance'),
              ('tel', 'soins-m', 'Le suivi de cicatrisation sur téléphone')],
    'Passer': [('nav', 'contact', 'Une question de la FAQ s’ouvre, puis le plan, les horaires et les contacts en pied de page')],
    'Pensé pour': [('tel', 'mobile', 'Le site parcouru sur téléphone : menu, métiers, galerie, prise de rendez-vous, carte cadeau et questions')],
},
 'la-soute': {
    'Un hublot': [('clip', 'hublot', 'Le hublot se construit, ses huit rivets en place, puis prend la place du O dans le nom')],
    'La saison': [('clip', 'saison', 'Le visuel de saison, puis les pages de la brochure qui défilent')],
    'Les affiches': [('clip', 'affiches', 'Les affiches de la saison qui viennent s’empiler, une par soirée')],
    'Le site': [('nav', 'site', 'Le site : le menu de l’agenda, le filtre par style, la page d’un concert puis le panier de la billetterie'),
                ('tel', 'site-m', 'Le site sur téléphone : accueil, menu, agenda, concert et réservation')],
 },
 'flouz': {
    'Un point': [('tel', 'tableau', 'Le tableau de bord : les budgets se remplissent, puis la courbe change selon la catégorie choisie')],
    'Le budget': [('tel', 'budget', 'Le budget du mois, puis le budget inversé : le revenu et l’épargne saisis, la répartition se recalcule')],
    'Des objectifs': [('tel', 'objectifs', 'Les objectifs d’épargne qui se remplissent, puis le résumé de la semaine')],
    'Saisir': [('tel', 'saisie', 'Une dépense saisie au clavier, sa catégorie choisie, puis ajoutée en tête de liste')],
 },
 'ellipse-saison-2025-2026': {
    'La brochure': [('plan', 'brochure', 'La brochure se feuillette de la couverture à la quatrième : sommaire, agenda, puis une page par rendez-vous')],
    'Les déclinaisons': [('plan', 'declinaisons', 'Des murs de supports qui débordent du cadre et défilent en sens opposés : les publications, les stories, les affiches, puis les programmes, les marque-pages et le kakémono')],
 },
 'ellipse-saison-septembre-decembre-2026': {
    'La brochure': [('plan', 'brochure', 'La brochure se feuillette de la couverture à la quatrième : sommaire, agenda, puis les rendez-vous mois par mois')],
    'Les déclinaisons': [('plan', 'declinaisons', 'Des murs de supports qui débordent du cadre et défilent en sens opposés : les publications, les stories, puis les affiches')],
 },
 'festin-d-mouettes-2025': {
    'Les déclinaisons': [('plan', 'declinaisons', 'Des murs de supports qui défilent en sens opposés : les publications de chaque soirée, les stories, puis l’affiche et le menu')],
 },
 'festin-d-mouettes-2026': {
    'Les déclinaisons': [('plan', 'declinaisons', 'Des murs de supports qui défilent en sens opposés : les publications de chaque soirée, les stories, puis l’affiche et le menu')],
 },
 'mjc-la-marelle': {
    'Un pôle': [('plan', 'pages', 'La brochure se feuillette : activités, école de musique, jeunesse et familles, insertion et culture, chaque pôle dans la même grammaire')],
 },
 'fill': {
    'Un fil': [('nav', 'accueil', 'Les créations pendent au fil de l’accueil, puis la bascule entre collectivité et entreprise change les exemples et la page défile')],
    'Estimer': [('nav', 'simu', 'La composition du mois : un profil de commune, quelques supports ajoutés, la formule et le prix qui suivent'),
                ('tel', 'simu-m', 'La même composition sur téléphone, avec la formule en bas de l’écran')],
    'Un bilan': [('nav', 'bilan', 'Une adresse saisie, trois questions, puis le bilan canal par canal et une publication composée sur les vœux de la commune'),
                 ('tel', 'bilan-m', 'Le même bilan sur téléphone')],
    'La méthode': [('nav', 'fonct', 'Une demande racontée en quatre messages, les étapes pour démarrer, puis le calendrier des trois mois à venir')],
}}

def _film(i, n, t, titre, se, ps, fl):
    slug = fl[0][3]
    def v(k, nom, alt):
        return ('<video muted loop playsinline preload="none" poster="/projets/%s/mo/%s.webp" aria-label="%s" data-mo>'
                '<source src="/projets/%s/mo/%s.mp4" type="video/mp4"></video>') % (slug, nom, alt, slug, nom)
    nav = [x for x in fl if x[0] == 'nav']; tel = [x for x in fl if x[0] == 'tel']
    m = ''
    if nav: m += '<div class="cs-nav"><span class="cs-bar"><i></i><i></i><i></i></span><div class="cs-ec">%s</div></div>' % v(*nav[0][:3])
    if tel: m += '<div class="cs-tel"><div class="cs-ec">%s</div></div>' % v(*tel[0][:3])
    for c in [x for x in fl if x[0] == 'plan']: m += '<div class="cs-plan">%s</div>' % v(*c[:3])
    clip = [x for x in fl if x[0] == 'clip']
    for c in clip: m += '<div class="cs-clip">%s</div>' % v(*c[:3])
    k = 'v-plan' if any(x[0] == 'plan' for x in fl) else 'v-clip' if clip else ('v-duo' if nav and tel else ('v-nav' if nav else 'v-tel'))
    x = i / (n - 1) if n > 1 else 0
    return ('<section class="cs-f %s"%s style="--k:%d;--x:%.3f;--xm:%d" aria-labelledby="c%d"><span class="cs-o" aria-hidden="true">%s</span>'
            '<div class="cs-fi cs-vi%s"><div class="cs-tx"><h2 class="d" id="c%d" style="--l:%d">%s%s</h2>%s</div><div class="cs-vt %s">%s</div></div></section>') % (
        t, ' data-dark' if t == 'u-noir' else '', i, x, i % 3, i + 1, titre, ' inv' if i % 2 else '', i + 1, max(len(titre), 9), titre,
        '<span class="it">%s</span>' % se if se else '', ''.join('<p>%s</p>' % p for p in ps), k, m)

def _tel(im):  # une capture d'écran de téléphone se présente dans un téléphone, pas à nu
    try:
        from PIL import Image
        w, h = Image.open(os.path.join(D, '..', im.lstrip('/'))).size
        return ' tel' if w / h < .6 else ''
    except Exception: return ''

def _carte(im):  # aperçu en 4:5 à dominante photo ou maquette, s'il existe
    c = re.sub(r'cover-480\.webp$', 'carte-480.webp', im)
    return c if os.path.exists(os.path.join(D, '..', c.lstrip('/'))) else im

def _pile(chs, t0):
    # le dossier du projet : chaque chapitre est une feuille à onglet qui vient se poser sur la précédente au défilement
    n = len(chs); h = ''
    for i, (titre, se, ps, ims, li) in enumerate(chs):
        t = ['u-papier', 'u-noir'][(i + t0) % 2]
        if ims and ims[0] == 'MO':
            h += _film(i, n, t, titre, se, ps, ims[1:]); continue
        im = ims[0] if ims else None
        tels = bool(ims) and all('tel' in x[1] for x in ims)
        ims = ims[:4] if tels else ims[:5]
        figs = ''.join('<figure class="cs-im%s%s"><img src="%s" alt="%s" width="%s" height="%s" loading="lazy" decoding="async"></figure>' % (
            ' a' if k == 0 else ' b', ' tel' if 'tel' in x[1] else '', x[0], x[4], x[2], x[3]) for k, x in enumerate(ims))
        x = i / (n - 1) if n > 1 else 0
        h += ('<section class="cs-f %s"%s style="--k:%d;--x:%.3f;--xm:%d" aria-labelledby="c%d"><span class="cs-o" aria-hidden="true">%s</span>'
              '<div class="cs-fi%s%s"><div class="cs-tx"><h2 class="d" id="c%d" style="--l:%d">%s%s</h2>%s</div>%s</div></section>') % (
            t, ' data-dark' if t == 'u-noir' else '', i, x, i % 3, i + 1, titre, ' inv' if i % 2 else '', '' if (ims or li) else ' seul', i + 1, max(len(titre), 9), titre,
            '<span class="it">%s</span>' % se if se else '', ''.join('<p>%s</p>' % p for p in ps),
            '<div class="cs-fg %s">%s</div>' % ('tels' if tels else 'n%d' % len(ims), figs) if ims else
            ('<ul class="cs-li">%s</ul>' % ''.join('<li><b>%s</b><span>%s</span></li>' % x for x in li) if li else ''))
    return '<div class="cs-pile" style="--n:%d">%s</div>' % (n, h)

# Pli : une matinée d'atelier. À chaque heure, le papier qui traînait sur la table et l'écran qui le règle, bord à bord dans la feuille.
# (photo, alternative, traits de crayon qui barrent le papier une fois réglé [viewBox 1040 × 1400], film, alternative)
MATINEE = {
 'La marque': ('MARQUE',),
 '8 h 04': ('m-carnet', 'La même liste de choses à faire, recopiée deux fois sur une page de cahier', ['M236 1064C420 860 640 560 872 262'], 'm-jour', 'Le programme du jour : la relance à faire maintenant, puis quatre choses à suivre et ce qui est parti tout seul'),
 '8 h 05': ('m-devis', 'Un devis de 7 800 €, annoté au stylo rouge : relancer', ['bM590 566C690 520 820 520 944 478', 'bM612 588C720 552 830 540 930 512'], 'm-relance', 'La relance déjà écrite, relue, envoyée d’un appui long, puis pliée'),
 '8 h 21': ('m-lea', 'Un post-it rose : acompte Léa, reçu ? 3 420', ['M556 806l54 66c30-76 74-138 142-196'], 'm-acompte', 'Le projet de Léa avance d’une étape quand l’acompte arrive'),
 '8 h 26': ('m-nadia', 'Le mail de Nadia, annoté à chiffrer, sous un post-it : rappeler Nadia', ['M548 356C660 300 800 210 908 122', 'bM404 1016C500 984 650 960 760 900'], 'm-devis', 'Une ligne ajoutée au devis, le total recalculé, l’envoi puis la signature'),
 '8 h 31': ('m-compte', 'Une addition posée au dos d’une enveloppe, entre deux tickets de caisse', ['M150 960C290 920 460 880 616 806'], 'm-argent', 'Ce qui est rentré dans le mois, les six derniers mois et ce qui reste à encaisser'),
 '8 h 33': ('m-avis', 'Une annonce découpée, la date limite entourée : trop tard ?', ['bM496 962C610 900 730 936 866 862'], 'm-veille', 'Deux annonces trouvées pendant la nuit, la première gardée d’un geste'),
 '8 h 35': ('m-table', 'La table dégagée : il ne reste que le pli rouge et le crayon', [], 'm-seul', 'La liste de ce que l’outil a envoyé seul dans la journée, avec l’heure'),
}
_PI = '/projets/plateforme-interne/'
def _vid(nom, alt):
    return ('<video muted loop playsinline preload="none" poster="%smo/%s.webp" aria-label="%s" data-mo><source src="%smo/%s.mp4" type="video/mp4"></video>') % (_PI, nom, alt, _PI, nom)
_PLANCHE = ('<div class="ma-pl"><div class="ma-t1"><b>8&#8239;240&nbsp;€</b><span>Besley, les titres</span></div>'
            '<div class="ma-t2"><b>Relancer Paul Marchand</b><span>Libre Franklin, les textes</span></div>'
            '<ul class="ma-co">%s</ul></div>') % ''.join('<li style="--c:%s;--t:%s">%s</li>' % x for x in (
            ('#1C2354', '#FBF6EB', 'Encre'), ('#FBF6EB', '#1C2354', 'Crème'), ('#E4452A', '#FBF6EB', 'Rouge'), ('#F8B9C9', '#1C2354', 'Rose'), ('#FFCB45', '#1C2354', 'Jaune'), ('#A9CBE8', '#1C2354', 'Bleu')))
def _matinee(chs, t0):
    n = len(chs); h = ''
    for i, (titre, se, ps, _, _) in enumerate(chs):
        t = ['u-papier', 'u-noir'][(i + t0) % 2]; m = MATINEE[titre.replace('\u00a0', ' ')]
        tx = '<div class="cs-tx"><h2 class="d" id="c%d" style="--l:9">%s<span class="it">%s</span></h2>%s</div>' % (i + 1, titre, se, ''.join('<p>%s</p>' % p for p in ps))
        if m[0] == 'MARQUE':
            c = ' marque'; v = '<div class="ma-fi">%s</div>' % _vid('m-marque', 'Une bande de papier rouge se plie trois fois et forme le p de Pli'); fin = _PLANCHE
        else:
            c = ' inv' if i % 2 == 0 else ''; fin = ''
            tr = '<svg viewBox="0 0 1040 1400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">%s</svg>' % ''.join('<path%s pathLength="1" d="%s" style="--i:%d"/>' % (' class="b"' if p[0] == 'b' else '', p.lstrip('b'), k) for k, p in enumerate(m[2])) if m[2] else ''
            v = '<figure class="ma-ph"><img src="%simg/%s.webp" alt="%s" width="1040" height="1400" loading="lazy" decoding="async">%s</figure><div class="ma-ec">%s</div>' % (_PI, m[0], m[1], tr, _vid(m[3], m[4]))
        h += ('<section class="cs-f ma %s"%s style="--k:%d;--x:%.3f;--xm:%d" aria-labelledby="c%d"><span class="cs-o" aria-hidden="true">%s</span><div class="ma-g%s">%s%s</div>%s</section>') % (
            t, ' data-dark' if t == 'u-noir' else '', i, i / (n - 1), i % 3, i + 1, titre, c, tx, v, fin)
    return '<div class="cs-pile" style="--n:%d">%s</div>' % (n, h)

def etude(slug):
    d = _lit(slug); rub, contact_t, g = _RUB.get(d['rub'], _RUB['culture'])
    bref = dict(d['bref']); ctx = bref.get('Contexte', ''); nb = bref.get('Supports produits', '')
    meta = d['meta'] + ([('Supports', nb)] if nb else [])
    k = d['k']
    mo = MOTION.get(slug, {})
    if mo:  # les rubriques en ligne montrent le site en mouvement (films tirés du code du projet) à la place des captures
        d['ch'] = [(a, b, ps, [('MO',) + tuple(x + (slug,) for x in mo[c]) for c in mo if a.startswith(c)][0] if any(a.startswith(c) for c in mo) else ims, li) for a, b, ps, ims, li in d['ch']]
    # teintes : en remontant depuis le contact (noir), autres projets clair, supports sombre, puis le dossier en alternance ;
    # si la première feuille du dossier est sombre, le contexte prend une feuille claire à lui, sinon il reste sous la carte d'en-tête
    apres = (['sup'] if d['sup'] else []) + (['vois'] if d['vois'] else [])
    n = len(d['ch']); ordre = ['ch'] * n + apres
    C = ['u-papier' if (len(ordre) - 1 - i) % 2 == 0 else 'u-noir' for i in range(len(ordre))]
    seul = n and C[0] == 'u-noir'
    ctx_h = '<div class="w cs-b"><p class="pv-c">%s</p><dl class="cs-m">%s</dl></div>' % (ctx, ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in meta))
    h = ('<section class="sec feuille cs-hs u-noir" data-dark aria-labelledby="h1"><div class="w">'
         '<p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/%s/">%s</a></p>'
         '<div class="cs-hero"><span class="im"><img src="%s" alt="%s" fetchpriority="high" decoding="async"></span>'
         '<span class="lab"><h1 class="d" id="h1">%s<span class="it">%s</span></h1></span>'
         '<span class="lab-d"><small>%s</small><em>%s</em></span></div></div>%s</section>') % (
        d['rub'], rub, d['cover'][0], d['cover'][1], d['nom'], d['se'], k[1] if len(k) > 1 else rub, k[0] if k else '', '' if seul else ctx_h)
    if seul: h += '<section class="sec feuille cs-ct u-papier" aria-label="Le projet en bref">%s</section>' % ctx_h
    if n: h += (_matinee if slug == 'plateforme-interne' else _pile)(d['ch'], 0 if C[0] == 'u-papier' else 1)
    T = C[n:]
    j = 0
    if d['sup']:
        sombre = T[j] == 'u-noir'
        h += ('<section class="sec feuille cs-sp %s"%s aria-labelledby="t-sp"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-sp">Les supports<span class="it">produits</span></h2></div></div>'
              '<div class="cs-sr rv" role="region" aria-label="Supports produits" tabindex="0">%s</div></div></section>') % (
            T[j], ' data-dark' if sombre else '',
            ''.join('<figure class="cs-s%s"><img src="%s" alt="" loading="lazy" decoding="async"><figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (_tel(im), im, b, s.rstrip('.')) for im, b, s in d['sup']))
        j += 1
    if d['vois']:
        sombre = T[j] == 'u-noir'
        h += ('<section class="sec feuille cs-vo %s"%s aria-labelledby="t-vo"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-vo">Autres projets<span class="it">%s</span></h2></div></div>'
              '<div class="rail rv" role="region" aria-label="Autres projets">%s</div>'
              '<p class="sc-ac rv"><a class="bt ct" href="/metiers/%s/">Voir %s %s</a></p></div></section>') % (
            T[j], ' data-dark' if sombre else '', {'culture': 'Des lieux, des saisons', 'sites': 'D’autres sites', 'outils': 'D’autres outils'}.get(d['rub'], ''),
            ''.join('<a class="rc" href="%s"><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></a>' % (l, _carte(i), b, sp) for l, i, b, sp in d['vois']),
            d['rub'], {'culture': 'la culture', 'sites': 'les sites', 'outils': 'les outils'}.get(d['rub'], ''), ar())
    h += contact_r(contact_t, g)
    page('projets/' + slug, d['title'], d['desc'], 'https://studioes.fr/projets/%s/' % slug, AG(h), ld=d['ld'], og='projets/%s/img/og.jpg' % slug)

for _s in ETUDES: etude(_s)
