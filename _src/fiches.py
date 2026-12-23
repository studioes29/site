# ---------- Fiches projet : le gabarit unique (La Marelle d'abord, les autres suivent) ----------
# Une fiche = une scène d'ouverture, le contexte, 3 à 5 rubriques, puis une planche de livrables. Rien d'autre.
# Chaque rubrique prend un des quatre formats, tous dans le même cadre 16/10, donc toujours à la même hauteur :
#   comparer : deux vues côte à côte, nommées (avant et après)      image  : un support en gros plan
#   signes   : couleur, caractères, détails de la charte             film   : le support en mouvement
# Les prises de vue viennent de _src/mockups/studio3d (même lumière, même papier, même table pour tous les projets).
FICHES = {
 'mjc-la-marelle': {
    'titre': 'MJC La Marelle, refonte de la brochure de saison · Studio ES',
    'desc': 'MJC Centre social La Marelle, à Scaër : refonte de la brochure de saison 2025/2026, 24 pages au format A5. Un projet Studio ES, basé en Bretagne.',
    'og': 'La brochure de saison d’une MJC change d’identité : une couverture en puzzle, une seule couleur, deux caractères.',
    'mots': 'brochure de saison, refonte, identité visuelle, MJC, centre social, mise en page, Scaër, Finistère',
    'rub': 'culture', 'nom': 'La Marelle', 'se': 'Une saison, une couleur', 'cat': 'MJC et centre social', 'quoi': 'Refonte de la brochure de saison',
    'couv': 'La brochure 2025/2026 de La Marelle, fermée puis ouverte sur deux pages de spectacles',
    'ctx': 'Chaque été, la MJC de Scaër imprime son année : spectacles, ateliers, école de musique, jeunesse, laverie, friperie. Pour 2025/2026, sa brochure change d’identité.',
    'meta': [('Client', 'MJC Centre social La Marelle, Scaër'), ('Intervention', 'Refonte de la brochure de saison 2025/2026'), ('Discipline', 'Direction artistique, mise en page'), ('Livrables', 'Brochure A5 de 24 pages, version en ligne')],
    'rubriques': [
        ('comparer', 'La refonte', 'd’une saison à l’autre', 'La brochure précédente donnait une couleur à chaque rubrique, en fond plein sur presque toutes les pages. La nouvelle n’en garde qu’une, un vert d’eau, et rend le blanc au texte.',
            [('avant', '2024/2025', 'La brochure 2024/2025 : couverture orange, pages vertes, roses et bleues'), ('apres', '2025/2026', 'La brochure 2025/2026 : couverture illustrée, pages blanches et titres vert d’eau')]),
        ('image', 'La couverture', 'un puzzle de visages', 'Des visages tous différents, un par pièce, réunis dans une seule image. C’est l’idée d’une maison ouverte à tous, comprise avant même de lire le titre.',
            [('macro', 'La couverture en gros plan : des visages illustrés sur des pièces de puzzle, le nom de la MJC surligné de vert d’eau')]),
        ('signes', 'L’identité', 'une couleur, deux caractères', 'Hagrid, large et très grasse, porte les titres. Elza, plus fine, donne les informations. Un aplat clair glissé sous les mots signale ce qu’il faut retenir.',
            [('couleur', '#508885', 'Vert d’eau', ''), ('large', 'hagrid.svg', 'Hagrid', 'Pleure pas bonhomme, titre d’un spectacle'), ('plein', 'edito.svg', 'L’aplat', 'Edito, titre blanc posé sur un aplat plus clair', '#508885'), ('', 'infos.svg', 'Elza', 'Durée 1 h, à partir de 10 ans, extrait de l’encadré pratique'), ('haut', 'ecole.svg', 'À la verticale', 'École de musique, titre de rubrique écrit à la verticale')]),
        ('film', 'Les pages', 'une grille qui se répète', 'Un spectacle, une page : la photographie, le titre, l’encadré pratique, le texte, toujours au même endroit. Les ateliers se rangent sur deux colonnes, à côté d’un titre écrit à la verticale.',
            [('pages', 'La brochure se feuillette : édito, spectacles, ateliers, école de musique, friperie')]),
    ],
    'planche': ('La brochure à plat : couverture, quatrième de couverture et cinq doubles pages, toutes à la même échelle',
        [('Brochure de saison', 'A5, 24 pages'), ('Fichier pour l’imprimeur', 'PDF avec fonds perdus et traits de coupe'), ('Version en ligne', 'PDF en doubles pages')]),
 },
}

def _f_img(slug, n, alt, tailles='(max-width:860px) 92vw, 60vw', tot=False):
    b = 'projets/%s/img/%s' % (slug, n); w, h = taille('/%s.webp' % b)
    return '<img src="/%s.webp" srcset="/%s-900.webp 900w, /%s.webp %dw" sizes="%s" alt="%s" width="%d" height="%d" %s decoding="async">' % (b, b, b, w, tailles, alt, w, h, 'fetchpriority="high"' if tot else 'loading="lazy"')

def _f_cadre(slug, fmt, L):
    if fmt == 'comparer':
        return ''.join('<figure class="fp-c%s">%s<figcaption>%s</figcaption></figure>' % (' ap' if i else '', _f_img(slug, n, alt, '(max-width:860px) 46vw, 30vw'), lab) for i, (n, lab, alt) in enumerate(L))
    if fmt == 'image': return _f_img(slug, L[0][0], L[0][1])
    if fmt == 'film':
        n, alt = L[0]; r = '/projets/%s/mo/%s' % (slug, n)
        return '<video muted loop playsinline preload="none" poster="%s.webp" aria-label="%s" data-mo><source src="%s.mp4" type="video/mp4"></video>' % (r, alt, r)
    h = ''
    for t in L:
        if t[0] == 'couleur': h += '<figure class="fp-s co" style="--c:%s"><figcaption>%s<small>%s</small></figcaption></figure>' % (t[1], t[2], t[1])
        else: h += '<figure class="fp-s %s"%s><img src="/projets/%s/img/%s" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>' % (t[0], ' style="--c:%s"' % t[4] if len(t) > 4 else '', slug, t[1], t[3], t[2])
    return h

def fiche(slug):
    f = FICHES[slug]; rub, contact_t, g = _RUB[f['rub']]; R = f['rubriques']; n = len(R)
    # teintes en alternance depuis le contact (noir) : autres projets clair, livrables noir, rubriques, puis contexte
    T = ['u-noir' if (n - i) % 2 == 0 else 'u-papier' for i in range(n)]
    ctx = '<div class="w cs-b"><p class="pv-c">%s</p><dl class="cs-m">%s</dl></div>' % (f['ctx'], ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in f['meta']))
    r = '/projets/%s/img/' % slug
    h = ('<section class="sec feuille cs-hs u-noir" data-dark aria-labelledby="h1"><div class="w">'
         '<p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/%s/">%s</a></p>'
         '<div class="cs-hero fp-h"><span class="im"><picture><source media="(max-width:860px)" srcset="%scarte.webp"><source media="(max-aspect-ratio:13/10)" srcset="%scover-m.webp">'
         '<img src="%scover.webp" alt="%s" fetchpriority="high" decoding="async"></picture></span>'
         '<span class="lab"><h1 class="d" id="h1">%s<span class="it">%s</span></h1></span><span class="lab-d"><small>%s</small><em>%s</em></span></div></div>%s</section>') % (
        f['rub'], rub, r, r, r, f['couv'], f['nom'], f['se'], f['cat'], f['quoi'], '' if T[0] == 'u-noir' else ctx)
    if T[0] == 'u-noir': h += '<section class="sec feuille cs-ct u-papier" aria-label="Le projet en bref">%s</section>' % ctx
    h += '<div class="cs-pile" style="--n:%d">' % n
    for i, (fmt, t, se, p, L) in enumerate(R):
        h += ('<section class="cs-f %s"%s style="--k:%d;--x:%.3f;--xm:%d" aria-labelledby="c%d"><span class="cs-o" aria-hidden="true">%s</span><div class="cs-fi%s"><div class="cs-tx"><h2 class="d" id="c%d" style="--l:%d">%s<span class="it">%s</span></h2><p>%s</p></div>'
              '<div class="fp-v v-%s">%s</div></div></section>') % (T[i], ' data-dark' if T[i] == 'u-noir' else '', i, i / max(1, n - 1), i % 3, i + 1, t, ' inv' if i % 2 else '', i + 1, max(9, len(t)), t, se, p, fmt, _f_cadre(slug, fmt, L))
    h += '</div>'
    alt, li = f['planche']
    h += ('<section class="sec feuille fp-l u-noir" data-dark aria-labelledby="t-sp"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-sp">Les livrables<span class="it">à la même échelle</span></h2></div></div>'
          '<div class="fp-p rv"><picture><source media="(max-width:860px)" srcset="%splanche-m.webp">%s</picture></div>'
          '<ul class="fp-li rv">%s</ul></div></section>') % (r, _f_img(slug, 'planche', alt, '92vw'), ''.join('<li><b>%s</b><span>%s</span></li>' % x for x in li))
    h += ('<section class="sec feuille cs-vo u-papier" aria-labelledby="t-vo"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-vo">Autres projets<span class="it">%s</span></h2></div></div>'
          '<div class="rail rv" role="region" aria-label="Autres projets">%s</div><p class="sc-ac rv"><a class="bt ct" href="/metiers/%s/">Voir %s %s</a></p></div></section>') % (
        'Des lieux, des saisons' if f['rub'] == 'culture' else 'Sites et outils',
        ''.join('<a class="rc" href="%s"><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></a>' % (pj_url(s), pj_img(s, True), PROJETS[s][0], PROJETS[s][1])
                for s in pj_liste(*(('culture',) if f['rub'] == 'culture' else ('sites', 'outils')), sauf=slug)),
        f['rub'], {'culture': 'la culture', 'sites': 'les sites', 'outils': 'les outils'}[f['rub']], ar())
    h += contact_r(contact_t, g)
    url = 'https://studioes.fr/projets/%s/' % slug
    ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "CreativeWork", "@id": url + "#projet", "name": f['titre'].split(' · ')[0], "url": url, "inLanguage": "fr-FR", "image": url + "img/og.jpg",
        "creator": {"@id": "https://studioes.fr/#studio"}, "keywords": f['mots'], "description": f['desc']},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Studio ES", "item": "https://studioes.fr/"}, {"@type": "ListItem", "position": 2, "name": rub, "item": "https://studioes.fr/metiers/%s/" % f['rub']}, {"@type": "ListItem", "position": 3, "name": f['nom'], "item": url}]}]}, ensure_ascii=False)
    page('projets/' + slug, f['titre'], f['desc'], url, AG(h), ld=ld, og='projets/%s/img/og.jpg' % slug)
