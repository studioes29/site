# Prises de vue 3D des supports imprimés

`lib3d.py` met en scène de vraies feuilles (épaisseur, pli, courbe, reflet du papier couché) dans Blender : mêmes papiers, même lumière et même table pour tous les projets.

- Installer : `pip install bpy` (Blender en module Python, sans carte graphique).
- Pages : extraire le PDF d'impression au format rogné (`pages.py` lit la TrimBox), 2 400 px de haut.
- Une scène par projet : `marelle.py` sert de modèle. `python3 marelle.py .4 hero carte` donne un essai rapide, `python3 marelle.py 1 …` la version définitive.
- Feuilletage : `python3 marelle.py 1 film 0 1`, puis `prep.py` et `film.sh` assemblent le film et les images du site.

Règles
- Ouverture : la table prend la couleur du projet, les supports laissent libre le bas à gauche (titre) et le haut à droite (étiquette).
- Comparaison et livrables : table sable, identique partout.
- Livrables (`planche`) : vue de dessus sans perspective, tous les supports à la même échelle, mêmes marges sur les quatre côtés. Une version en hauteur pour le téléphone (`planchem`).
- Jamais de page montrant un visage d'enfant ni des coordonnées personnelles en gros plan.
