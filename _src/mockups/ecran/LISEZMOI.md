# Sites et outils : l'écran éclaire la pièce

Les imprimés vivent au soleil d'une fenêtre (`../lumiere/`). Les sites et les outils vivent dans une pièce en fin de jour : un ordinateur portable, le vrai site en marche sur l'écran, et rien d'autre. La couleur du mur et de la table est celle du projet.

1. `cap.py <url> <adresse> <sortie.png> <teinte de la barre>` : capture du site, avec une barre de navigateur neutre.
2. `cfg.py` : un jeu de couleurs par projet (`P`), un cadrage par format (`cadres`).
3. `go.sh <format> <réduction> <tirages> <sortie> <projet>` : calcul (Blender en module Python, `pip install bpy`) puis tirage. Essai : `go.sh cover 4 24 essai pie`. Final : `go.sh cover 1 36 s_pie/cover pie` (environ cinq minutes).

## Films, livrables et téléphone (décembre 2026)
- `filme.py`, `films_pie.py`, `films_fil.py` : films des sites image par image. Le script tient l'horloge de la page (minuteries, animations CSS), donc trente images par seconde exactes.
- `go.sh film 1 18 p_pie pie '{"rot":-8,"passes":1}'` : la pièce écran éteint, puis douze régions de l'écran. `ecran_film.py p_pie fr/pie_site pie_barre.png 1.15 fx/pie_site` : chaque image du site éclaire le clavier et la table de ses couleurs.
- `planches.py 1 24 pie fil pie:1 fil:1` : les livrables, écrans posés à plat et imprimés. `monte_sites.py pie fil` : tous les formats du site.
- Téléphone sur son support : cadrages `tel` et `tel-43`, projet `pli`.

## Applications sur téléphone : flouz. et Pli (décembre 2026)
- `apps/flouz/index.html` et `apps/pli/app.html` : les deux applications, à garder (elles avaient été perdues une fois). `apps/pli/desk.py` contient la version ordinateur de Pli.
- `apps/ecrans.py` : écrans nets (x3). `apps/films_app.py` : films image par image. `apps/ident_app.py` : tuiles de la marque. `apps/comparer.py` et `apps/avant.py` : vues côte à côte. Les chemins attendent `/home/claude/w/app`.
- `go.sh tel-film 1 18 p_flz flz '{"passes":1}'` : la pièce, écran du téléphone éteint, puis douze régions de l'écran (environ treize minutes). `pose_app.py tableau budget saisie relance devis bureau` pose les films et les encode.
- Bannières : cadrages `tel`, `tel-m`, `tel-43`, `tel-carte`, projets `flz` et `pli`. Le disque jaune sous flouz. reprend le point du logo.
