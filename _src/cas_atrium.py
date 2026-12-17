"""Étude de cas Atrium : page construite sur le gabarit de La Soute, à partir des visuels du dossier client (projets/atrium/img/).
Usage : python3 _src/cas_atrium.py puis python3 _src/cas_refonte.py"""
import os, re, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(R, 'projets/la-soute/index.html'), encoding='utf8').read()
URL = 'https://studioes.fr/projets/atrium/'
TITRE = 'Atrium, brochure de saison et bâche · Studio ES'
DESC = 'Atrium, saison 2025/2026 : couverture, mise en page de la brochure de saison et bâche. Un projet Studio ES, basé en Bretagne.'
head = T[:T.index('<main>')]
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITRE, head, count=1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\1' + DESC, head, count=1)
head = head.replace('https://studioes.fr/projets/la-soute/img/og.jpg', URL + 'img/og.jpg').replace('https://studioes.fr/projets/la-soute/', URL)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1' + TITRE, head, count=1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1Un ciel pour toute la saison : couverture, brochure et bâche.', head, count=1)
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CreativeWork", "@id": URL + "#projet", "name": "Atrium, brochure de saison et bâche", "url": URL, "image": URL + "img/og.jpg", "description": DESC,
     "creator": {"@type": "ProfessionalService", "@id": "https://studioes.fr/#studio", "name": "Studio ES"}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Studio ES", "item": "https://studioes.fr/"},
                                                    {"@type": "ListItem", "position": 2, "name": "Culture", "item": "https://studioes.fr/metiers/culture/"},
                                                    {"@type": "ListItem", "position": 3, "name": "Atrium", "item": URL}]}]}
head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', head, count=1, flags=re.S)
m = T[T.index('<main>'):T.index('</main>')]
fin = m[m.index('<section class="end'):]          # appel à l'action et autres projets, repris tels quels
def ch(i, t, se, tx, ims):
    return ('<section class="ch" aria-labelledby="c%d">\n  <div class="tx" data-r>\n    <h2 class="d" id="c%d">%s <span class="se">%s</span></h2>\n    <p>%s</p>\n  </div>\n'
            '  <div class="gal" tabindex="0" role="region" aria-label="Galerie">\n%s\n  </div>\n</section>') % (
        i, i, t, se, tx, '\n'.join('    <img class="wide" data-r src="img/%s.webp" width="%d" height="%d" alt="%s" loading="lazy">' % x for x in ims))
main = '''<main>
<section class="fh w" aria-labelledby="t" style="--pc:#1F2A52;--pc2:#E3A2A6">
  <div class="tx">
    <p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/culture/">Culture</a></p>
    <h1 class="d" id="t">Atrium<span class="se">Un ciel pour toute la saison.</span></h1>
    <div class="k"><span>Brochure de saison et bâche</span><span>Lieu de spectacle</span></div>
    <dl class="meta">
    <div><dt>Client</dt><dd>Atrium</dd></div>
    <div><dt>Intervention</dt><dd>Couverture, brochure de saison, bâche</dd></div>
    <div><dt>Discipline</dt><dd>Direction artistique, mise en page</dd></div>
  </dl>
  </div>
  <div class="cd" data-r>
    <div class="chip"><div class="win"><img src="img/cover.webp" srcset="img/cover-800.webp 800w, img/cover.webp 1400w" sizes="(max-width: 860px) 100vw, 60vw" width="1400" height="980" fetchpriority="high" alt="La brochure de saison 2025/2026 de l’Atrium, ouverte sur une double page"></div><div class="lab"><b>Atrium</b><span>Brochure de saison et bâche</span><small>Lieu de spectacle</small></div></div>
  </div>
</section>
<section class="bref" aria-label="Le projet en bref"><div><dl><dt>Contexte</dt><dd>Un lieu de spectacle et sa saison 2025/2026&nbsp;: une brochure à mettre en page et une bâche pour l’annoncer sur place.</dd></dl></div><div><dl><dt>Le travail réalisé</dt><dd>Couverture, mise en page de la brochure de saison, bâche.</dd></dl></div><div><dl><dt>Supports produits</dt><dd class="nb">2 supports</dd></dl></div></section>

<div class="w">
''' + ch(1, 'La couverture,', 'un ciel pour la saison', 'Deux silhouettes devant un ciel rose et bleu&#8239;: l’image de la saison, la même sur la brochure et sur la bâche. Le nom du lieu et l’année s’y posent en blanc.', [('couv', 1600, 1200, 'La couverture de la brochure de saison de l’Atrium')]) + '\n' \
  + ch(2, 'Les pages,', 'un spectacle à la fois', 'Chaque spectacle a sa page&#8239;: la photographie en tête, le titre en grand, puis la date, la durée, le tarif et la distribution, toujours au même endroit.', [('page', 1200, 1600, 'Le détail d’une page de spectacle')]) + '\n' \
  + ch(3, 'La bâche,', 'la saison en grand', 'La couverture agrandie pour le lieu&#8239;: le nom et la saison se lisent de loin.', [('bache', 1600, 1200, 'La bâche de saison de l’Atrium, suspendue')]) + '''
</div>
<section class="cqd" aria-labelledby="cqd" style="padding-top:0"><div class="w"><h2 class="d" id="cqd" data-r>Les supports <span class="se">produits</span></h2></div>
  <div class="cqd-w" tabindex="0" role="region" aria-label="Livrables"><div class="mq" style="--ar:4/5"><figure><img src="img/couv.webp" alt="Couverture de la brochure" loading="lazy" decoding="async"><figcaption><b>Brochure de saison</b><span>Couverture et pages intérieures.</span></figcaption></figure><figure><img src="img/page.webp" alt="Page de spectacle" loading="lazy" decoding="async"><figcaption><b>Pages de spectacle</b><span>Un gabarit pour toute la saison.</span></figcaption></figure><figure><img src="img/bache.webp" alt="Bâche de saison" loading="lazy" decoding="async"><figcaption><b>Bâche</b><span>La couverture en grand format.</span></figcaption></figure></div></div></section>

''' + re.sub(r'<a href="/projets/mjc-la-marelle/">.*?</a>(?=<a)', lambda x: x.group(0), fin)
main = re.sub(r'(<section class="[^"]*?)\s+f-[nps]( f-s)?(?=")', r'\1', main)
os.makedirs(os.path.join(R, 'projets/atrium'), exist_ok=True)
open(os.path.join(R, 'projets/atrium/index.html'), 'w', encoding='utf8').write(head + main + T[T.index('</main>'):])
print('atrium :', len(head + main), 'caractères')
