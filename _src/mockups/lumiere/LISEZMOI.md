# Imprimés posés dans une vraie lumière

Validé dans son principe par la demande du 23 déc. 2026 : bannière, feuilletage et livrables doivent partager une lumière et des ombres crédibles.

La lumière n'est pas dessinée. Elle est relevée sur le mockup « mockup invit.psd » (dossier CLIENTS > PIERCEVAL TATTOO > Cartes cadeaux) : soleil d'une fenêtre sur une table en plâtre. Les calques extraits ne sont pas dans le dépôt.

1. `ex.py` : sort les calques de fond et de lumière du PSD.
2. `cam.py`, `plate.py` : retrouvent l'appareil photo (focale, angle) et l'échelle à partir des cartes, 21 cm de long comme une brochure A5.
3. `clean.py`, `fix.py` : retirent les cartes, gardent la lumière et le grain, situent la lampe d'après les ombres des montants.
4. `r.c` (gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm) et `scene.py` : posent la brochure (épaisseur, pliure, pages courbées) dans cette lumière. Les montants de la fenêtre passent sur le papier comme sur la table ; les ombres suivent la même lampe.
5. `hero.py` : bannière et carte (deux brochures entières à toutes les largeurs). `planche.py` : livrables. `flip.py`, `film.py` : feuilletage. `prep.py` : export vers la page.

Couleur de table : une teinte pâle de la couleur du projet, pour que les pages blanches et les aplats s'en détachent.

## L'Ellipse et Fest'in d'mouettes (décembre 2026)
Les fichiers d'origine n'étaient pas à portée : les pages, affiches et publications ont été remises à plat depuis les anciens films du site, dont la géométrie est connue (`recuperation/`).
1. `recuperation/unwrap.py` : les pages des deux brochures ; `mur.py` : publications, stories, affiches ; `quad.py`, `pieces.py`, `pieces2.py` : dépliants, kakémono, marque-pages ; `ident2.py` : les fenêtres de « L'identité ».
2. `hf.py` : bannières et cartes (un réglage par format) ; `pf.py` : livrables, affiches, composition ; `m25.py` : le menu 2025.
3. `film.py '{"NL":12,"TAB":"#CBDDE8","PG_":"…/e26/","H_":20.97,"PAS":0.62,"sortie":"f_e26"}'` : la brochure qui se feuillette ; `pub.py e26` : les publications qui défilent (boucle parfaite, la lumière ne bouge pas).
4. `monte.py e26 e25 f26 f25` : tous les formats du site. Images de partage : `_src/og.py`.
Tables : e26 bleu #CBDDE8, e25 vert tendre #DDE6CB, f26 pêche #F0D2BE, f25 lavande #C4CBE0.
La Soute : table bleu nuit #24275F, encre mate (`KS`) pour que les noirs et les bleus profonds le restent. Atrium : rose #EBCBD3. Aperçus de projet : 5:8, objets entre 6 et 68 % de la hauteur (le bas est couvert par le titre).

## La Petite Scène (décembre 2026)
Projet `pps`, table rouge #DE8B78, encre mate .20. Pages, affiches et publications refaites en 2026/2027 depuis les sources de la commande d'essai (dépôt dossiers). `ident_pps.py` : les fenêtres de « L'identité ». Film : `film.py '{"NL":16,"TAB":"#DE8B78","PG_":"…/pps/","H_":20.99,"PAS":0.5,"KS_":0.2,"sortie":"f_pps"}'`, puis `pub.py pps`, puis `enc2.py pages:pps publications:pps`.
