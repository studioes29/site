# Une page sur studioes.fr après chaque livraison

Une livraison notée dans Hors-champ demande une page : une **fiche projet** (site, outil, saison) ou une **galerie** par artiste et une pour le public (concert, festival). La page est d'abord construite **en essai** : à son adresse définitive, non référencée, sans aucun lien vers elle. Elle n'entre dans le site qu'après validation.

## Construire le site (à chaque étape)
```
python3 _src/build.py / . "index, follow, max-image-preview:large"
python3 _src/redirections.py ; python3 _src/securite.py ; python3 _src/sitemap.py
```
Puis `git status` : seules les pages concernées doivent changer (plus les empreintes de sécurité). Un projet étranger à la demande qui change : `git checkout -- projets/<slug>`.
Regarder la page à 1440, 820 et 390 px. Tests : `_src/outils/LISEZMOI.md` (qa.py au moins).
Commits : message générique, jamais le nom de la structure tant que la page est en essai. Pousser `HEAD:main` après `git pull --rebase --autostash`.

## Galerie photo
1. Un dossier par artiste, et un pour le public et l'ambiance : 5 à 14 photos, la plus forte en premier, fichiers nommés 01, 02… Aucun visage d'enfant en gros plan, rien d'un sous-dossier « non » ou « pas valide ».
2. `python3 _src/outils/essai.py photos <dossier> <id> "<Nom affiché>" scene "<Festival année>"` ; `public` pour le festival lui-même, dont le nom affiché est celui du festival, sans année.
3. `<id>` : le nom en minuscules avec des tirets, `pub-<festival>` pour le public. Si la page existe déjà, ajouter l'année.
4. Image de partage : une entrée dans `_src/og.json`, puis `python3 _src/og.py <dossier> <id>` et copier le fichier dans `og/`.

## Fiche projet
Modèles à suivre, et rien d'autre : `gros-temps` (site), `kerlaouen` (outil), `la-petite-scene` (saison) dans `_src/fiches.py`.
1. Lire l'entrée du modèle, puis regarder sa page en grand. Même structure : une scène d'ouverture, le contexte, 3 à 5 rubriques (`comparer`, `signes`, `image`, `film`), la planche de livrables.
2. Écrire l'entrée dans `FICHES`, ajouter le slug à `ETUDES` (`_src/etudes.py`) et sa ligne à `PROJETS` (`_src/projets.py`).
3. Visuels dans `projets/<slug>/img/` et films dans `projets/<slug>/mo/`, mêmes noms et mêmes formats que le modèle, dont `carte.webp` (1000 × 1600).
   - Site et outil : `_src/mockups/ecran/LISEZMOI.md`. Le vrai site en marche sur l'écran, dans une pièce en fin de jour, à la couleur du projet.
   - Saison : `_src/mockups/lumiere/LISEZMOI.md`. La brochure posée dans la lumière d'une fenêtre. Les calques de lumière ne sont pas dans le dépôt : ils viennent de l'ordinateur d'Ewen.
4. `python3 _src/outils/essai.py projet <slug>`, puis construire.

Textes : sobres, concrets, compréhensibles par quelqu'un qui n'y connaît rien, vocabulaire d'agence. La fiche parle de l'identité, de l'usage et de ce qui a été fait, pas de l'ancien site ni des éditions passées. Aucun chiffre inventé, aucun prix payé, aucun nom de contact, aucune donnée réelle d'usagers dans un écran. Pas de tiret long, petits mots liés au mot suivant, le mot « client » évité.
Images : aucun rendu qui fait « 3D » ou « IA », aucun objet coupé, encoches strictement celles du site.

## Après validation
`python3 _src/outils/essai.py publier <id ou slug> [...]`, construire, vérifier que la carte apparaît dans sa rubrique et que la page n'est plus en `noindex`, pousser. Vérifier l'adresse en ligne deux minutes plus tard.

## Page écartée
`python3 _src/outils/essai.py retirer <id ou slug>`, effacer les fichiers et les lignes indiqués, construire, pousser.
