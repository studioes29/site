# ---------- Études de cas : le socle commun (en-tête, menu, feuilles beige et noir, cartes à encoches, contact) ----------
# Lancé par build.py après refonte.py (mêmes fonctions : page, AG, contact_r, ar). Les contenus viennent des anciennes pages,
# figées dans _src/cas_src/<slug>.html : ce script ne fait que les lire et les remettre en page.
# ETUDES : projets déjà passés au nouveau gabarit (essai sur Atrium d'abord, les autres après validation).
import html as _h

ETUDES = []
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
    for s in re.findall(r'<section class="ch[ "].*?</section>', m, re.S):
        t = re.search(r'<h2[^>]*>(.*?)(?:<span class="se">(.*?)</span>)?</h2>', s, re.S)
        ps = [x.strip() for x in re.findall(r'<p>(.*?)</p>', s, re.S)]
        ims = [(_abs(slug, _attr(i, 'src')), _attr(i, 'class'), _attr(i, 'width'), _attr(i, 'height'), _attr(i, 'alt')) for i in re.findall(r'<img [^>]*>', s)]
        d['ch'].append((_t(t.group(1)).rstrip(','), _t(t.group(2) or ''), ps, ims))
    cq = re.search(r'<section class="cqd.*?</section>', m, re.S)
    d['sup'] = [(_abs(slug, _attr(f, 'src')), _t(b), _t(sp)) for f, b, sp in re.findall(r'<figure>(<img [^>]*>)<figcaption><b>(.*?)</b><span>(.*?)</span></figcaption></figure>', cq.group(0), re.S)] if cq else []
    vo = re.search(r'<section class="vois.*?</section>', m, re.S)
    d['vois'] = [(l, _abs(slug, i), _t(b), _t(sp)) for l, i, b, sp in re.findall(r'<a href="([^"]+)"><img src="([^"]+)"[^>]*><span><b>(.*?)</b><span>(.*?)</span></span></a>', vo.group(0), re.S)] if vo else []
    return d

def _ch(i, c, teinte, inv):
    titre, se, ps, ims = c
    sombre = teinte == 'u-noir'
    larges = [x for x in ims if 'wide' in x[1] or len(ims) == 1]
    figs = ''.join('<figure class="cs-im%s"><img src="%s" alt="%s" width="%s" height="%s" loading="lazy" decoding="async"></figure>' % (
        ' w' if (x in larges or len(ims) % 2 and k == len(ims) - 1) else '', x[0], x[4], x[2], x[3]) for k, x in enumerate(ims))
    return ('<section class="sec feuille cs-ch %s"%s aria-labelledby="c%d"><div class="w cs-g%s">'
            '<div class="cs-tx"><h2 class="d rv" id="c%d">%s%s</h2>%s</div>'
            '<div class="cs-fg">%s</div></div></section>') % (
        teinte, ' data-dark' if sombre else '', i, ' inv' if inv else '', i, titre, '<span class="it">%s</span>' % se if se else '',
        ''.join('<p class="rv">%s</p>' % p for p in ps), figs)

def etude(slug):
    d = _lit(slug); rub, contact_t, g = _RUB.get(d['rub'], _RUB['culture'])
    # teintes : la dernière feuille avant le contact (noir) est claire, et les feuilles alternent en remontant jusqu'à l'en-tête
    corps = ['ch'] * len(d['ch']) + (['sup'] if d['sup'] else []) + (['vois'] if d['vois'] else [])
    T = ['u-papier' if (len(corps) - 1 - k) % 2 == 0 else 'u-noir' for k in range(len(corps))]
    tete = 'u-noir' if (not T or T[0] == 'u-papier') else 'u-papier'
    bref = dict(d['bref']); ctx = bref.get('Contexte', ''); nb = bref.get('Supports produits', '')
    meta = d['meta'] + ([('Supports', nb)] if nb else [])
    k = d['k']
    h = ('<section class="sec feuille cs-hs %s"%s aria-labelledby="h1"><div class="w">'
         '<p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/%s/">%s</a></p>'
         '<div class="cs-hero"><span class="im"><img src="%s" alt="%s" fetchpriority="high" decoding="async"></span>'
         '<span class="lab"><h1 class="d" id="h1">%s<span class="it">%s</span></h1></span>'
         '<span class="lab-d"><small>%s</small><em>%s</em></span></div>'
         '<div class="cs-b"><p class="pv-c">%s</p><dl class="cs-m">%s</dl></div>'
         '</div></section>') % (
        tete, ' data-dark' if tete == 'u-noir' else '', d['rub'], rub, d['cover'][0], d['cover'][1], d['nom'], d['se'],
        k[1] if len(k) > 1 else rub, k[0] if k else '', ctx, ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in meta))
    j = 0
    for i, c in enumerate(d['ch']):
        h += _ch(i + 1, c, T[j], i % 2 == 1); j += 1
    if d['sup']:
        sombre = T[j] == 'u-noir'
        h += ('<section class="sec feuille cs-sp %s"%s aria-labelledby="t-sp"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-sp">Les supports<span class="it">produits</span></h2></div></div>'
              '<div class="rail rv" role="region" aria-label="Supports produits">%s</div></div></section>') % (
            T[j], ' data-dark' if sombre else '',
            ''.join('<div class="rc"><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></div>' % (im, b, s.rstrip('.')) for im, b, s in d['sup']))
        j += 1
    if d['vois']:
        sombre = T[j] == 'u-noir'
        h += ('<section class="sec feuille cs-vo %s"%s aria-labelledby="t-vo"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-vo">Autres projets<span class="it">%s</span></h2></div></div>'
              '<div class="rail rv" role="region" aria-label="Autres projets">%s</div>'
              '<p class="sc-ac rv"><a class="bt ct" href="/metiers/%s/">Voir %s %s</a></p></div></section>') % (
            T[j], ' data-dark' if sombre else '', {'culture': 'Des lieux, des saisons', 'sites': 'D’autres sites', 'outils': 'D’autres outils'}.get(d['rub'], ''),
            ''.join('<a class="rc" href="%s"><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></a>' % x for x in d['vois']),
            d['rub'], {'culture': 'la culture', 'sites': 'les sites', 'outils': 'les outils'}.get(d['rub'], ''), ar())
    h += contact_r(contact_t, g)
    page('projets/' + slug, d['title'], d['desc'], 'https://studioes.fr/projets/%s/' % slug, AG(h), ld=d['ld'], og='projets/%s/img/og.jpg' % slug)

for _s in ETUDES: etude(_s)
