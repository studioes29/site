"""Registre des projets : une seule source pour le nom, la ligne, la date et l'aperçu de chaque carte.
Toutes les rangées du site (accueil, Culture, Sites, Outils, « Autres projets ») lisent ce fichier : même aperçu et même texte partout,
ordre du plus récent au plus ancien. Un nouveau projet s'ajoute ici, avec son aperçu 5:8 dans projets/<slug>/img/carte.webp (1000 × 1600) et carte-480.webp (480 × 768).
Lancé par build.py avant refonte.py (variables RACINE et Image)."""
# slug : (nom, ligne sous le nom, date [saison : son ouverture ; festival, site, outil : sa sortie], rubriques)
PROJETS = {
    'la-petite-scene': ('La Petite Scène', 'Saison culturelle 2026/2027', '2026-09-26', ('culture',)),
    'kerlaouen': ('Kerlaouen', 'Prêt de matériel nautique', '2026-12-24', ('outils',)),
    'gros-temps': ('Gros Temps', 'Site d’auberge et réservation', '2026-12-24', ('sites',)),
    'plateforme-interne': ('Pli', 'Outil de gestion', '2026-12-23', ('outils',)),
    'fill': ('Fill', 'Marque, site et outils en ligne', '2026-12-22', ('sites',)),
    'pierceval-tattoo': ('Pierceval Tattoo', 'Site, réservation et carte cadeau', '2026-11-20', ('sites',)),
    'la-soute': ('La Soute', 'Saison culturelle 2026/2027', '2026-10-09', ('culture', 'sites')),
    'ellipse-saison-septembre-decembre-2026': ('L’Ellipse', 'Saison culturelle 2026/2027', '2026-09-12', ('culture',)),
    'festin-d-mouettes-2026': ('Fest’in d’mouettes', 'Édition 2026', '2026-07-16', ('culture',)),
    'flouz': ('flouz.', 'Application de budget', '2026-05-11', ('outils',)),
    'ellipse-saison-2025-2026': ('L’Ellipse', 'Saison culturelle 2025/2026', '2025-09-10', ('culture',)),
    'mjc-la-marelle': ('La Marelle', 'Saison culturelle 2025/2026', '2025-09-06', ('culture',)),
    'atrium': ('Atrium', 'Saison culturelle 2025/2026', '2025-09-05', ('culture',)),
    'festin-d-mouettes-2025': ('Fest’in d’mouettes', 'Édition 2025', '2025-07-17', ('culture',)),
}
def pj_url(s, *rub):
    """L'adresse d'un projet ; La Soute s'ouvre sur son site quand on vient de Sites ou d'Outils."""
    return '/projets/la-soute/site/' if s == 'la-soute' and rub and 'culture' not in rub else '/projets/%s/' % s
def pj_img(s, petit=False):
    """L'aperçu du projet, le même partout ; la version légère sert aux rangées de bas de page."""
    f = '/projets/%s/img/carte%s.webp' % (s, '-480' if petit else '')
    if petit and not os.path.exists(os.path.join(RACINE, f.lstrip('/'))):
        im = Image.open(os.path.join(RACINE, 'projets', s, 'img', 'carte.webp')).convert('RGB')
        im.resize((480, round(480 * im.height / im.width)), Image.LANCZOS).save(os.path.join(RACINE, f.lstrip('/')), quality=86, method=6)
    return f
def pj_liste(*rub, sauf=None):
    """Les projets d'une ou plusieurs rubriques, du plus récent au plus ancien."""
    return sorted((s for s, p in PROJETS.items() if s != sauf and s not in ESSAIS['projets'] and set(rub) & set(p[3])), key=lambda s: PROJETS[s][2], reverse=True)
