# Mises en situation à partir de vraies photos

Les rendus 3D ont été refusés le 23 déc. 2026 (lumière, ombres et angle qui font « IA »). On part de vraies photos de mockups déjà utilisées par le studio, dont on connaît l'impression d'origine à plat : on remplace l'impression, on garde la photo.

1. `reg.py`, `m1.py` : repérage de l'ancien visuel à plat dans la photo, au pixel près (pages courbes comprises).
2. `swap.py` : mesure de la lumière réelle sur le papier (noirs levés, éclairement), appliquée au nouveau visuel. Aucune ombre inventée.
3. `m1d.py`, `compo.py` : brochure ouverte (photo « Magazine Mockup Open »). `m2a.py`, `m2c.py` : pile de couvertures, tranches comprises, table recolorée. `hero.py` : cadrages de la bannière et de la carte, pile toujours entière.
4. `plats.py` : détail de couverture à plat et planche des livrables (lumière égale, une seule ombre courte).
5. `flip.html`, `film.py` : le feuilletage validé sur L'Ellipse.

Photos sources : dossier CLIENTS > ATRIUM (mockups et `post insta`), PDF à plat dans le même dossier. Elles ne sont pas dans le dépôt.
Formats de brochure : A5 et A4 (même proportion).
