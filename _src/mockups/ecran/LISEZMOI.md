# Sites et outils : l'écran éclaire la pièce

Les imprimés vivent au soleil d'une fenêtre (`../lumiere/`). Les sites et les outils vivent dans une pièce en fin de jour : un ordinateur portable, le vrai site en marche sur l'écran, et rien d'autre. La couleur du mur et de la table est celle du projet.

1. `cap.py <url> <adresse> <sortie.png> <teinte de la barre>` : capture du site, avec une barre de navigateur neutre.
2. `cfg.py` : un jeu de couleurs par projet (`P`), un cadrage par format (`cadres`).
3. `go.sh <format> <réduction> <tirages> <sortie> <projet>` : calcul (Blender en module Python, `pip install bpy`) puis tirage. Essai : `go.sh cover 4 24 essai pie`. Final : `go.sh cover 1 36 s_pie/cover pie` (environ cinq minutes).
