# Outils de travail du site

À recopier en début de session : `cp _src/outils/genere.sh /tmp/outil/genere.sh` (le script attend le site dans /home/claude/site).

## Construire
- Toute retouche se fait dans `_src`, jamais seulement dans la page en ligne : la construction suivante l'effacerait. Avant de publier, `git status` ne doit montrer que les pages voulues.
- `bash _src/outils/genere.sh` : build.py, redirections.py, securite.py, sitemap.py. Il masque les erreurs : en cas de doute, lancer `python3 _src/build.py "/" . "index, follow, max-image-preview:large"` seul.
- genere.sh ne copie pas `_src/socle.css` : faire `cp _src/socle.css socle.css` après chaque build, et augmenter `socle.css?v=` dans `_src/tpl.html`.
- `_src/s.css` se minifie à part : `npx lightningcss-cli@1 --minify _src/s.css -o s.css`, puis augmenter `s.css?v=`.
- Serveur local : `python3 -m http.server 8772` depuis la racine du site.

## Tester (Playwright, serveur local sur 8772)
- `tests/ct3.py` : formulaires et carte contact (attendu : « aucune erreur »).
- `tests/verif.py` : accueil, menu, parcours (attendu : « o erreurs: aucune » et « m erreurs: aucune »).
- `tests/qa.py` : toutes les pages, ordinateur et mobile (liens vers des redirections, ancres, débordements, images cassées ou étirées, boutons collés au bord, cibles tactiles).
- `tests/axe.py` : accessibilité automatique (axe-core, à installer avec `npm i axe-core@4` dans le dossier qui lance le script).
- `tests/parcours.py` : devis depuis chaque page d'offre, Saison, Voir tout, visionneuse, menu.
- `tests/flux.py` : module « Votre site, avant même d'en parler », avec un faux serveur.
- `tests/swipe.py` : défilement au doigt des rangées.
- `tests/etire.py` : images déformées (faux positifs sur les éléments pivotés de l'accueil).

## Motion des études de cas
- `motion/rec.py` : capture d'un site local en vidéo (curseur ou doigt), sortie mp4 H.264 et affiche webp.
- `motion/compo.py` : film composé à partir de captures pleine page.
- Les autres scripts sont les films déjà faits (flouz, MJC, La Soute).

## Fill
Le site Fill doit tourner en local sur le port 8793 (`python3 -m http.server 8793` depuis son dépôt).
- `fill_captures.py` : refait toutes les images de Fill (accueil, page projet, rubriques, partage).
- `motion/fill_rec.py` : refait les films de la page projet (accueil, simu, simu-m, bilan, bilan-m, fonct).
- Ensuite : `python3 _src/og.py <dossier> fill` et copier `fill.jpg` dans `og/`.
