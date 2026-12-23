# Imprimés posés dans une vraie lumière

Validé dans son principe par la demande du 23 déc. 2026 : bannière, feuilletage et livrables doivent partager une lumière et des ombres crédibles.

La lumière n'est pas dessinée. Elle est relevée sur le mockup « mockup invit.psd » (dossier CLIENTS > PIERCEVAL TATTOO > Cartes cadeaux) : soleil d'une fenêtre sur une table en plâtre. Les calques extraits ne sont pas dans le dépôt.

1. `ex.py` : sort les calques de fond et de lumière du PSD.
2. `cam.py`, `plate.py` : retrouvent l'appareil photo (focale, angle) et l'échelle à partir des cartes, 21 cm de long comme une brochure A5.
3. `clean.py`, `fix.py` : retirent les cartes, gardent la lumière et le grain, situent la lampe d'après les ombres des montants.
4. `r.c` (gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm) et `scene.py` : posent la brochure (épaisseur, pliure, pages courbées) dans cette lumière. Les montants de la fenêtre passent sur le papier comme sur la table ; les ombres suivent la même lampe.
5. `hero.py` : bannière et carte (deux brochures entières à toutes les largeurs). `planche.py` : livrables. `flip.py`, `film.py` : feuilletage. `prep.py` : export vers la page.

Couleur de table : une teinte pâle de la couleur du projet, pour que les pages blanches et les aplats s'en détachent.
