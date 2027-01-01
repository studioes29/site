"""Anciennes adresses de studioes.fr : une page de redirection immédiate vers la nouvelle adresse (GitHub Pages n'offre pas de 301).
Signal unique pour les moteurs : redirection, canonical vers la cible, pas de noindex (Google traite une redirection immédiate comme permanente).
Usage : python3 _src/redirections.py (puis python3 _src/securite.py sur les pages produites)."""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIBLES = {
    'a-propos': '/#contact', 'about': '/#contact', 'contact': '/#contact', 'services': '/',
    'photographie': '/metiers/photographie/', 'graphisme': '/metiers/culture/',
    'campagnes': '/metiers/culture/', 'portfolio': '/', 'projects': '/', 'work': '/',
    'budget': '/', 'campagne-festin-dmouettes-2025': '/projets/festin-d-mouettes-2025/', 'festin-dmouettes-2026': '/projets/festin-d-mouettes-2026/',
    'projets/festin-d-mouettes': '/projets/festin-d-mouettes-2025/', 'projets/saisons-ellipse': '/projets/ellipse-saison-2025-2026/', 'projets/ellipse-saison-2023-2024': '/projets/ellipse-saison-2025-2026/', 'projets/ellipse-saison-2024-2025': '/projets/ellipse-saison-2025-2026/', 'projets/festin-d-mouettes-2023': '/projets/festin-d-mouettes-2025/', 'projets/festin-d-mouettes-2024': '/projets/festin-d-mouettes-2025/',
    'la-soute-saison-culturelle-2627': '/projets/la-soute/', 'soute': '/projets/la-soute/', 'marelle': '/projets/mjc-la-marelle/',
    'recrutement': '/', 'voeux': '/',
    'digue': '/', 'square': '/', 'forum': '/',
    'covering-camion-frigorifique': '/metiers/culture/', 'signaletique-aire-de-carenage': '/metiers/culture/', 'un-sac-qui-a-la-cote': '/metiers/culture/', 'editions': '/metiers/culture/',
    # refonte 2027 : pages remplacées ou retirées
    'metiers/sites-et-outils': '/metiers/sites/', 'metiers/graphisme': '/metiers/culture/', 'offres': '/tarifs/', 'realisations': '/',
    'identites': '/metiers/culture/', 'affiches': '/metiers/culture/', 'atrium': '/projets/atrium/', 'signaletique': '/metiers/culture/',
    **{x: '/metiers/photographie/' for x in ('starfish', 'perceval', 'synapson', 'the-avener', 'sara-lugo', 'inauguration', 'voeux-ph', 'forum-asso', 'commemo', 'fl-auto-photo')},
    **{'projets/' + x: '/' for x in ('academie-des-sports', 'boucherie-les-fistons', 'budget-participatif', 'campagnes-de-recrutement', 'christopher-poupon', 'creche-oceane', 'don-d-organes',
                                     'elodie-viconte', 'ete-sportif', 'fl-auto', 'laureen-boudigou', 'maison-ble', 'mam-our-et-merveilles', 'molan-move', 'objectif-zero-plastique', 'voeux-2025')},
}
GABARIT = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Studio ES</title><link rel="canonical" href="https://studioes.fr{c}">'
           '<meta http-equiv="refresh" content="0; url={u}"><script>location.replace("{u}")</script></head><body><a href="{u}">Studio ES</a></body></html>\n')
for d, u in CIBLES.items():
    f = os.path.join(R, d, 'index.html')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf8').write(GABARIT.format(u=u, c=u.split('#')[0]))
print(len(CIBLES), 'redirections')
