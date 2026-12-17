"""Fin des études de cas : plus de « Parlons-en », un bouton vers l'offre du métier, feuille de style à jour."""
import re, io
FIN = {'atrium': ('Chiffrée', 'Composer ma saison', '/metiers/culture/#saison'), 'la-soute': ('Chiffrée', 'Composer ma saison', '/metiers/culture/#saison'),
       'mjc-la-marelle': ('Chiffrée', 'Composer ma saison', '/metiers/culture/#saison'), 'festin-d-mouettes': ('Chiffré', 'Voir l’offre', '/metiers/culture/#saison'),
       'saisons-ellipse': ('Chiffré', 'Voir l’offre', '/metiers/culture/#saison'), 'fill': ('Chiffrée', None, None),
       'flouz': ('Chiffrée', 'Voir les formules', '/metiers/outils/#offre'), 'pierceval-tattoo': ('Chiffré', 'Voir les formules', '/metiers/sites/#offre'),
       'plateforme-interne': ('Chiffré', 'Voir les formules', '/metiers/outils/#offre')}
for slug, (acc, lib, url) in FIN.items():
    p = 'projets/%s/index.html' % slug; h = io.open(p, encoding='utf8').read()
    h = re.sub(r'<span class="se">[^<]*</span>(</h2>\s*<div class="bts")', '<span class="se">%s sous 48 heures</span>\\1' % acc, h, count=1)
    if lib: h = re.sub(r'(<section class="end[^>]*>.*?)<a class="bt bt-a" href="[^"]*">[^<]*<', lambda m: m.group(1) + '<a class="bt bt-a" href="%s">%s<' % (url, lib), h, count=1, flags=re.S)
    h = re.sub(r'/projets/cas\.css\?v=\d+', '/projets/cas.css?v=3', h)
    io.open(p, 'w', encoding='utf8').write(h)
