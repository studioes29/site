# ---------- Fiches projet : le gabarit unique (La Marelle d'abord, les autres suivent) ----------
# Une fiche = une scène d'ouverture, le contexte, 3 à 5 rubriques, puis une planche de livrables. Rien d'autre.
# Chaque rubrique prend un des quatre formats, tous dans le même cadre 16/10, donc toujours à la même hauteur :
#   comparer : une carte, deux fenêtres nommées     image  : une photo ou un détail à plat, plein cadre
#   signes   : couleur, caractères, détails de la charte             film   : le support en mouvement
# Aucun rendu 3D : les mises en situation partent de vraies photos de mockups (_src/mockups/photo), les autres vues sont à plat.
FICHES = {
 'mjc-la-marelle': {
    'titre': 'MJC La Marelle, brochure de saison 2025/2026 · Studio ES',
    'desc': 'MJC Centre social La Marelle, à Scaër : identité et mise en page de la brochure de saison 2025/2026, 24 pages au format A5. Un projet Studio ES, basé en Bretagne.',
    'og': 'La brochure de saison d’une MJC change d’identité : une couverture en puzzle, une seule couleur, deux caractères.',
    'mots': 'brochure de saison, identité visuelle, MJC, centre social, mise en page, Scaër, Finistère',
    'rub': 'culture', 'nom': 'La Marelle', 'se': 'Une saison, une couleur', 'cat': 'MJC et centre social', 'quoi': 'Brochure de saison 2025/2026',
    'couv': 'Deux brochures 2025/2026 de La Marelle au soleil d’une fenêtre : la couverture en puzzle de visages et le dos vert d’eau',
    'ctx': 'Chaque été, la MJC de Scaër imprime son année : spectacles, ateliers, école de musique, jeunesse, laverie, friperie. Pour 2025/2026, sa brochure prend une nouvelle identité.',
    'meta': [('Client', 'MJC Centre social La Marelle, Scaër'), ('Intervention', 'Brochure de saison 2025/2026'), ('Discipline', 'Direction artistique, mise en page'), ('Livrables', 'Brochure A5 de 24 pages, version en ligne')],
    'rubriques': [
        ('image', 'La couverture', 'un puzzle de visages', 'Des visages tous différents, répartis sur les pièces, réunis dans une seule image. C’est l’idée d’une maison ouverte à tous, comprise avant même de lire le titre.',
            [('couv', 'Détail de la couverture : des visages illustrés sur des pièces de puzzle, le nom de la MJC souligné de vert d’eau')]),
        ('signes', 'L’identité', 'une couleur, deux caractères', 'Hagrid, large et très grasse, porte les titres. Elza, plus fine, donne les informations. Un aplat clair glissé sous les mots signale ce qu’il faut retenir.',
            [('couleur', '#508885', 'Vert d’eau', ''), ('large', 'hagrid.svg', 'Hagrid', 'Pleure pas bonhomme, titre d’un spectacle'), ('plein', 'edito.svg', 'L’aplat', 'Edito, titre blanc posé sur un aplat plus clair', '#508885'), ('', 'infos.svg', 'Elza', 'Durée 1 h, à partir de 10 ans, extrait de l’encadré pratique'), ('haut', 'ecole.svg', 'À la verticale', 'École de musique, titre de rubrique écrit à la verticale')]),
        ('image', 'La composition', 'un spectacle par page', 'La photographie occupe le haut de la page, coupée net. Viennent ensuite le titre, l’encadré pratique et le texte sur trois colonnes, toujours dans cet ordre.',
            [('compo', 'La brochure ouverte sur deux spectacles : photographie en haut de page, titre vert d’eau, encadré pratique et colonnes de texte')]),
        ('film', 'Les pages', 'de la couverture au dos', 'Les ateliers se rangent sur deux colonnes, à côté d’un titre écrit à la verticale. L’édito, la page jeunesse et les ressources passent sur fond vert d’eau.',
            [('pages', 'La brochure se feuillette de la couverture au dos : édito, rendez-vous, spectacles, ateliers, école de musique, friperie, informations pratiques')]),
    ],
    # ce que coche le bouton de fin de projet dans la carte de contact : métier, besoin (libellés de carte.js)
    'comme': ('Culture', 'Brochure de saison'),
    'planche': ('La brochure posée sur une table au soleil : couverture, dos et cinq doubles pages', 'une brochure, deux fichiers',
        [('Brochure de saison', 'A5, 24 pages'), ('Fichier pour l’imprimeur', 'PDF avec fonds perdus et traits de coupe'), ('Version en ligne', 'PDF en doubles pages')]),
 },
 'ellipse-saison-septembre-decembre-2026': {
    'titre': 'L’Ellipse, saison culturelle 2026/2027 · Studio ES',
    'desc': 'L’Ellipse, saison culturelle 2026/2027 : brochure de 24 pages de septembre à décembre, affiches, programme trimestriel et publications. Un projet Studio ES, basé en Bretagne.',
    'og': 'Une photographie coupée par une vague, un titre très noir : la même grille pour la brochure, l’affiche et la publication de la semaine.',
    'mots': 'saison culturelle, brochure de saison, pôle culturel, médiathèque, affiche, programme, Bretagne',
    'rub': 'culture', 'nom': 'L’Ellipse', 'se': 'Une vague, une grille', 'cat': 'Pôle culturel', 'quoi': 'Saison culturelle 2026/2027',
    'couv': 'Deux brochures de l’Ellipse au soleil d’une fenêtre : la couverture, deux jongleurs devant un mur de pierre, et le dos beige',
    'ctx': 'L’Ellipse réunit une salle de spectacle et une médiathèque. Pour 2026/2027, la programmation passe à deux brochures par an, la première de septembre à décembre.',
    'meta': [('Lieu', 'Salle de spectacle et médiathèque'), ('Intervention', 'Saison, septembre à décembre 2026'), ('Discipline', 'Direction artistique, édition'), ('Livrables', 'Brochure, affiches, programme, publications')],
    'rubriques': [
        ('signes', 'L’identité', 'une vague sous la photographie', 'Une vague coupe le bas de chaque photographie. Dessous, le titre très noir, le nom de la compagnie posé sur un aplat bleu pâle, puis la date et le lieu.',
            [('large', 'titre.webp', 'Le titre', 'Shoe & Shoes, Scopitone & cie, titre et compagnie d’un spectacle'), ('couleur', '#E2EDF6', 'Bleu pâle', ''), ('', 'date.webp', 'La date', 'Jeudi 3 décembre à 9 h 30'), ('bord', 'vague.webp', 'La vague', 'Le bas d’une photographie coupé par une vague blanche'), ('haut', 'pastilles.svg', 'Les repères', 'Les couleurs qui classent les rendez-vous dans l’agenda')]),
        ('image', 'La composition', 'un spectacle par page', 'La photographie ouvre la page, le titre suit. Les informations pratiques tiennent dans une colonne étroite à gauche, le texte à droite, toujours au même endroit.',
            [('compo', 'La brochure ouverte sur deux spectacles, Baktana et Dømåj : photographie, vague, titre et informations pratiques')]),
        ('film', 'Les pages', 'quatre mois en 24 pages', 'Le sommaire et l’agenda ouvrent la brochure. Les rendez-vous suivent mois par mois, avec une couleur pour chaque temps fort.',
            [('pages', 'La brochure se feuillette de la couverture au dos : sommaire, édito, agenda, spectacles, ateliers et animations')]),
        ('image', 'Les affiches', 'une par rendez-vous', 'Un atelier de la médiathèque a droit à la même affiche qu’un concert. La grille ne bouge pas : seules la photographie et les informations changent.',
            [('affiches', 'Des affiches côte à côte, Ciné club, Shoe & Shoes et Café Litté, sur la même grille')]),
        ('film', 'Les publications', 'la semaine en ligne', 'Chaque rendez-vous a sa publication et sa story. On y retrouve la vague, le titre et la date dans le même ordre que sur l’affiche.',
            [('publications', 'Les publications et les stories de la saison défilent sur trois colonnes')]),
    ],
    'comme': ('Culture', 'Déclinaisons de la saison'),
    'planche': ('Les supports posés sur une table au soleil : programme d’automne, brochure fermée et doubles pages', 'une saison complète',
        [('Brochure', '24 pages, de septembre à décembre'), ('Affiches', 'A2 et A3, une par rendez-vous'), ('Programme trimestriel', 'A3, l’automne à la médiathèque'), ('Publications et stories', 'Une par rendez-vous')]),
 },
 'ellipse-saison-2025-2026': {
    'titre': 'L’Ellipse, saison culturelle 2025/2026 · Studio ES',
    'desc': 'L’Ellipse, saison culturelle 2025/2026 : visuel de saison, brochure de 44 pages, kakémono, marque-pages, programmes trimestriels et affiches. Un projet Studio ES, basé en Bretagne.',
    'og': 'Un portrait traversé de ciel pour toute la saison, du panneau d’affichage au marque-page.',
    'mots': 'saison culturelle, visuel de saison, brochure, kakémono, pôle culturel, médiathèque, Bretagne',
    'rub': 'culture', 'nom': 'L’Ellipse', 'se': 'Un visuel, une saison', 'cat': 'Pôle culturel', 'quoi': 'Saison culturelle 2025/2026',
    'couv': 'Deux brochures de l’Ellipse au soleil d’une fenêtre : la couverture, un portrait traversé de ciel, et le dos bleu',
    'ctx': 'L’Ellipse réunit une salle de spectacle et une médiathèque : concerts, théâtre, expositions et ateliers. Un seul visuel annonce toute la saison, de septembre à juillet.',
    'meta': [('Lieu', 'Salle de spectacle et médiathèque'), ('Intervention', 'Saison culturelle 2025/2026'), ('Discipline', 'Direction artistique, édition'), ('Livrables', 'Visuel, brochure, affiches, kakémono')],
    'rubriques': [
        ('comparer', 'Le visuel', 'un portrait traversé de ciel', 'Un visage, une fleur jaune et le nom de l’Ellipse en capitales condensées. La même image sert au grand panneau d’affichage, au kakémono et au marque-page.',
            [('panneau', 'Panneau', 'Le visuel de saison sur un grand panneau d’affichage au crépuscule'), ('kakemono', 'Kakémono', 'Le visuel de saison sur un kakémono, avec les têtes d’affiche')]),
        ('signes', 'L’identité', 'des capitales hautes et étroites', 'Les titres sont hauts, étroits, tout en capitales. Les noms et les lieux s’écrivent dans un caractère rond, plus fin. Le bleu vient du ciel de la couverture.',
            [('large plein', 'titre.webp', 'Le titre', 'Piano Piano, Babx et Adrien Mondot, titre d’un spectacle', '#131211'), ('couleur', '#DBEFF6', 'Bleu pâle', ''), ('', 'date.webp', 'La date', 'Du 1er juillet au 29 août'), ('plein', 'ellipse.webp', 'Le nom', 'Ellipse, saison culturelle, blanc sur le bleu du ciel', '#3A8BD3'), ('haut pose', 'marque.webp', 'Le marque-page', 'Le marque-page, recto et verso : Lire, c’est rêver les yeux ouverts, puis les horaires')]),
        ('image', 'La composition', 'la photographie en pleine page', 'Pour un concert, la photographie occupe toute la page et le texte se pose sur sa partie sombre. Tarifs et billetterie restent en bas, au même endroit.',
            [('compo', 'La brochure ouverte sur deux concerts, Sémaphore et Lupo : photographie en pleine page, titre condensé, informations en bas')]),
        ('film', 'Les pages', 'onze mois en 44 pages', 'L’agenda de la saison tient sur une double page. Les rendez-vous suivent dans l’ordre du calendrier : les concerts en pleine page, les ateliers par deux.',
            [('pages', 'La brochure se feuillette de la couverture au dos : sommaire, édito, agenda, concerts, expositions et ateliers')]),
        ('image', 'Les affiches', 'une grille, tous les formats', 'La photographie en grand, le titre par-dessus, les informations sur une bande blanche en bas. Une affiche se reconnaît de loin, quel que soit le rendez-vous.',
            [('affiches', 'Des affiches côte à côte, Pyjama Party, Aux portes de la lumière et Piano Piano, sur la même grille')]),
    ],
    'comme': ('Culture', 'Déclinaisons de la saison'),
    'planche': ('Les supports posés sur une table au soleil : kakémono, brochure, programmes trimestriels et marque-pages', 'une saison complète',
        [('Brochure', '44 pages, de septembre à juillet'), ('Kakémono', '99 × 204 cm'), ('Programmes', 'Automne, hiver, printemps'), ('Affiches', 'Du A3 au grand format'), ('Marque-pages', 'Recto verso, avec les horaires')]),
 },
 'festin-d-mouettes-2026': {
    'titre': 'Fest’in d’mouettes 2026 · Studio ES',
    'desc': 'Fest’in d’mouettes 2026 : affiche, dépliant menu et publications d’un festival d’été gratuit. Direction artistique et campagne par Studio ES, basé en Bretagne.',
    'og': 'Une mouette en tablier, un menu, une couleur par soirée : la campagne d’un festival d’été gratuit.',
    'mots': 'festival, affiche de festival, dépliant, campagne, réseaux sociaux, Finistère, Bretagne',
    'rub': 'culture', 'nom': 'Fest’in d’mouettes', 'nomh': 'Fest’in<br>d’mouettes', 'se': 'La mouette en cuisine', 'cat': 'Festival d’été', 'quoi': 'Édition 2026',
    'couv': 'Le dépliant du festival au soleil d’une fenêtre : la mouette en tablier en couverture, posée sur le menu ouvert et ses cinq couleurs',
    'ctx': 'Quatrième édition d’un festival d’été gratuit : cinq jeudis de concerts et d’animations, du 16 juillet au 13 août 2026. Le programme se lit toujours comme un menu.',
    'meta': [('Dates', '16 juillet au 13 août 2026'), ('Intervention', 'Campagne du festival'), ('Discipline', 'Direction artistique, édition'), ('Livrables', 'Affiche, dépliant, coloriage, publications')],
    'rubriques': [
        ('image', 'L’affiche', 'la mouette passe au tablier', 'Tablier, fouet, lunettes de soleil, et la plage au couchant derrière elle. L’affiche annonce d’abord que tout est gratuit, puis les cinq dates.',
            [('affiche', 'Trois affiches du festival dans un panneau, sur un mur de briques, devant un passant')]),
        ('signes', 'L’identité', 'une couleur par soirée', 'Jaune, rose, vert, bleu, orange : chaque jeudi a la sienne. Elle tient lieu de repère sur le dépliant, la publication et la story.',
            [('large logo', 'logo.webp', 'Le logo', 'Fest’in d’mouettes, le logo du festival'), ('bord', 'couleurs.svg', 'Cinq soirées', 'Jaune, rose, vert, bleu et orange'), ('', 'mot.webp', 'Le titre', 'Menu, titre du dépliant'), ('couleur', '#F732A1', 'Rose', ''), ('bord', 'cadre.webp', 'Le cadre', 'La photographie dans un cadre arrondi de la couleur de la soirée')]),
        ('image', 'Le menu', 'le programme à emporter', 'Fermé, le dépliant montre la mouette. Ouvert, il se lit comme une carte de restaurant : de l’apéro au digestif, une case par soirée.',
            [('menu', 'Le dépliant fermé tenu au-dessus du dépliant ouvert, avec le menu et ses cinq cases de couleur')]),
        ('film', 'Les publications', 'des cadres qui se suivent', 'La photographie se pose dans un cadre arrondi de la couleur de la soirée. D’une publication à l’autre, les cadres se suivent comme une seule bande.',
            [('publications', 'Les publications et les stories du festival défilent sur trois colonnes')]),
    ],
    'comme': ('Culture', 'Déclinaisons de la saison'),
    'planche': ('Les supports posés sur une table au soleil : affiche, dépliant ouvert et fermé, stories', 'la campagne d’un été',
        [('Affiche', 'Du A3 au 120 × 176 cm'), ('Dépliant', '148 × 296 mm ouvert'), ('Coloriage', 'Pour les enfants'), ('Publications et stories', 'Une par soirée')]),
 },
 'festin-d-mouettes-2025': {
    'titre': 'Fest’in d’mouettes 2025 · Studio ES',
    'desc': 'Fest’in d’mouettes 2025 : affiche, bâche, dépliant, bracelets, sous-bocks et publications d’un festival d’été gratuit. Direction artistique et campagne par Studio ES, basé en Bretagne.',
    'og': 'Apéro, entrée, plat, dessert, digestif : un festival d’été gratuit qui se lit comme un menu.',
    'mots': 'festival, affiche de festival, bâche, dépliant, goodies, campagne, Finistère, Bretagne',
    'rub': 'culture', 'nom': 'Fest’in d’mouettes', 'nomh': 'Fest’in<br>d’mouettes', 'se': 'Un festival à la carte', 'cat': 'Festival d’été', 'quoi': 'Édition 2025',
    'couv': 'Le dépliant du festival au soleil d’une fenêtre : la mouette au foulard en couverture, posée sur le menu',
    'ctx': 'Troisième édition d’un festival d’été gratuit, du 17 juillet au 14 août 2025. Apéro, entrée, plat, dessert, digestif : chaque soirée prend le nom d’un plat.',
    'meta': [('Dates', '17 juillet au 14 août 2025'), ('Intervention', 'Campagne du festival'), ('Discipline', 'Direction artistique, édition'), ('Livrables', 'Affiche, bâche, dépliant, objets, publications')],
    'rubriques': [
        ('comparer', 'L’affiche', 'une terrasse au coucher du soleil', 'La mouette au foulard tient la carte sur une terrasse. La même scène, au trait, devient un coloriage pour les enfants.',
            [('affiche', 'Affiche', 'L’affiche du festival dans un panneau de rue, devant un mur de briques'), ('coloriage', 'Coloriage', 'Le coloriage tiré de l’affiche, posé sur une pierre')]),
        ('image', 'La bâche', 'quatre mètres de large', 'En très large, la mouette garde sa place à gauche et la liste des groupes prend le reste. Le logo et les dates font le lien entre les deux.',
            [('bache', 'La bâche du festival tendue sur son cadre, avec la mouette à gauche et la liste des groupes')]),
        ('signes', 'L’identité', 'l’encre d’une carte de restaurant', 'Un rouge sombre sur un papier crème, un titre épais, des dates inclinées comme un coup de tampon : le programme prend l’allure d’une carte.',
            [('large plein logo', 'logo.webp', 'Le logo', 'Fest’in d’mouettes, le logo du festival', '#F3E2CC'), ('couleur', '#A9293A', 'Rouge carte', ''), ('plein', 'mot.webp', 'Le titre', 'Menu, titre du dépliant', '#F3E2CC'), ('plein', 'plat.webp', 'Le plat', 'Entrée, le 24 juillet, titre de soirée', '#F3E2CC'), ('haut pose plein', 'etiquette.webp', 'L’étiquette', 'Le nom du groupe sur un cadre de papier, avec l’étiquette du plat', '#F3E2CC')]),
        ('image', 'Le menu', 'le programme à emporter', 'Le dépliant se présente comme une carte de restaurant : les plats deviennent des soirées, les prix deviennent des horaires.',
            [('menu', 'Le dépliant du festival, ouvert sur le menu, puis retourné sur la mouette')]),
        ('film', 'Les publications', 'un plat, une publication', 'La photographie est prise dans un cadre de papier, le nom du groupe écrit en grand, l’étiquette du plat posée dans l’angle.',
            [('publications', 'Les publications et les stories du festival défilent sur trois colonnes')]),
    ],
    'comme': ('Culture', 'Déclinaisons de la saison'),
    'planche': ('Les supports posés sur une table au soleil : affiche, dépliant, publications et stories', 'la campagne d’un été',
        [('Affiche', 'Du A3 au 120 × 176 cm'), ('Bâche', '4 × 1,2 m'), ('Dépliant', '148 × 148 mm fermé'), ('Objets', 'Bracelets, sous-bocks, coloriage'), ('Publications et stories', 'Une par soirée')]),
 },
 'la-petite-scene': {
    'titre': 'La Petite Scène, saison culturelle 2026/2027 · Studio ES',
    'desc': 'La Petite Scène, théâtre et jeune public : identité, brochure de saison de 32 pages, affiches, programme de poche et publications pour douze spectacles. Un projet Studio ES, basé en Bretagne.',
    'og': 'Une grande chaise pour le théâtre du soir, une petite chaise rouge pour les enfants : on sait à qui s’adresse chaque spectacle avant de lire.',
    'mots': 'saison culturelle, théâtre, jeune public, brochure de saison, affiche de spectacle, programme de poche, identité visuelle, Bretagne',
    'rub': 'culture', 'nom': 'La Petite Scène', 'se': 'Deux chaises, deux publics', 'cat': 'Théâtre et jeune public', 'quoi': 'Saison culturelle 2026/2027',
    'couv': 'Deux brochures de La Petite Scène au soleil d’une fenêtre, sur une table rouge : une petite chaise rouge posée sur une grande chaise en bois, fond jaune',
    'ctx': 'Un théâtre de 180 places et une saison complète : douze spectacles, la moitié le soir pour les adultes, l’autre en journée pour les enfants. On doit savoir au premier regard lequel est pour qui.',
    'meta': [('Lieu', 'Théâtre de 180 places'), ('Intervention', 'Identité, saison 2026/2027'), ('Discipline', 'Direction artistique, édition'), ('Livrables', 'Brochure, affiches, programme, publications')],
    'rubriques': [
        ('signes', 'L’identité', 'l’heure s’assoit sur une chaise', 'Une grande chaise en bois pour le théâtre, une petite chaise rouge pour les enfants. Elles se glissent dans l’heure du spectacle, sur fond vert le soir, sur fond bleu en journée.',
            [('large bord', 'heure.webp', 'L’heure', '20 h 30, les minutes assises sur la grande chaise en bois ; 15 h, avec la petite chaise rouge'), ('plein', 'nom.svg', 'Le nom', 'La Petite Scène, écrit en Sansita', '#F9BE3C'), ('bord', 'couleurs.svg', 'Cinq couleurs', 'Jaune, vert nuit, bleu ciel, rouge et crème'), ('bord', 'objet.webp', 'Un objet', 'Un téléphone jaune posé sur la grande chaise, pour un seule en scène'), ('bord', 'salle.webp', 'La salle', 'Des rangées de petites chaises rouges sur fond jaune, une par place')]),
        ('film', 'Les pages', 'douze spectacles, 32 pages', 'L’agenda annonce le jeu : bleu pour les enfants, vert pour le théâtre. Chaque spectacle tient ensuite en une image, un titre et une heure, sur une double page.',
            [('pages', 'La brochure se feuillette de la couverture au dos : ouverture, agenda, douze spectacles, prix et réservation')]),
        ('image', 'La composition', 'une image, une heure', 'La page de gauche ne porte aucun texte. À droite, le titre, l’histoire en deux phrases, puis l’heure en très grand. Durée, âge et tarif suivent sur une ligne, toujours au même endroit.',
            [('compo', 'La brochure ouverte sur Dernier car pour Kerlaouen : un vieux car rouge et blanc, sept chaises alignées, et 20 h 30 en grand')]),
        ('image', 'Les affiches', 'une par spectacle', 'La même image, recadrée pour la rue. Le titre passe au centre, l’heure et sa chaise restent en bas à droite, lisibles depuis le trottoir d’en face.',
            [('affiches', 'Des affiches côte à côte : Oust, le loup !, Madame Personne et Les Marées basses')]),
        ('film', 'Les publications', 'la saison en ligne', 'Chaque date a sa publication, sa story, sa bannière et son visuel d’écran. Des gabarits vides permettent d’ajouter une date en cours de saison sans repartir de zéro.',
            [('publications', 'Les publications et les stories des douze spectacles défilent sur trois colonnes')]),
    ],
    'comme': ('Culture', 'Brochure de saison'),
    'planche': ('Les supports posés sur une table rouge au soleil : affiche de la saison, brochure fermée et doubles pages', 'une saison complète',
        [('Brochure de saison', 'A5, 32 pages'), ('Affiches', 'A3, la saison et ses douze dates'), ('Programme de poche', 'Les douze dates sur un dépliant'), ('Publications et écrans', 'Quatre formats par spectacle'), ('Gabarits', 'Modifiables, pour une date ajoutée')]),
 },
 'la-soute': {
    'titre': 'La Soute, saison culturelle 2026/2027 · Studio ES',
    'desc': 'La Soute, scène de musiques actuelles : identité, brochure de saison de 32 pages, affiches, site internet avec billetterie, visuels web et supports sur place. Un projet Studio ES, basé en Bretagne.',
    'og': 'Une soute se regarde par un hublot : il remplace le O du nom, cadre la photographie, et suit le public jusqu’à la billetterie.',
    'mots': 'identité visuelle, brochure de saison, scène de musiques actuelles, affiche de concert, site internet, billetterie, Bretagne',
    'rub': 'culture', 'nom': 'La Soute', 'se': 'La saison vue du hublot', 'cat': 'Scène de musiques actuelles', 'quoi': 'Saison culturelle 2026/2027',
    'couv': 'Deux brochures de La Soute au soleil d’une fenêtre : la couverture, un groupe vu dans un hublot, et le dos bleu nuit',
    'ctx': 'Une salle de concerts dans un ancien entrepôt du port, et une dixième saison à annoncer. Une soute se regarde par un hublot : toute l’identité part de là, du logo à la billetterie.',
    'meta': [('Lieu', 'Scène de musiques actuelles'), ('Intervention', 'Identité, saison 2026/2027, site'), ('Discipline', 'Direction artistique, édition, développement'), ('Livrables', 'Identité, brochure, affiches, site, supports')],
    'rubriques': [
        ('signes', 'L’identité', 'un hublot à la place du O', 'Un anneau, huit rivets : le hublot remplace le O du nom et sert seul de symbole. Autour, des titres très hauts, huit couleurs franches et des éclats découpés comme des autocollants.',
            [('large', 'logo.webp', 'Le logo', 'La Soute, avec un hublot à la place du O'), ('bord', 'couleurs.svg', 'Huit couleurs', 'Nuit, soufre, corail, lilas, rose, pêche, ciel et menthe'), ('', 'titre.webp', 'Le titre', 'Louve, Béton doux : capitales très grasses, puis très fines'), ('bord', 'hublot.webp', 'Le hublot', 'Le hublot seul, un anneau et huit rivets, avec ses tracés de construction'), ('', 'eclats.svg', 'Les éclats', 'Un soleil, une fleur et deux étoiles de couleur')]),
        ('film', 'Les pages', 'dix-huit rendez-vous, 32 pages', 'L’agenda s’ouvre en jaune soufre, puis chaque soirée prend sa couleur. En couverture, le groupe apparaît dans le hublot, percé dans la façade de la salle.',
            [('pages', 'La brochure se feuillette de la couverture au dos : éditos, agenda, concerts, temps fort, informations pratiques')]),
        ('image', 'La composition', 'une soirée, une couleur', 'Le nom du groupe mord sur la photographie, posé sur la couleur de la page. L’éclat signale la soirée, l’encadré donne le tarif et l’heure des portes.',
            [('compo', 'La brochure ouverte sur deux concerts : Louve Majeure en lilas, Noémie Karval en pêche')]),
        ('image', 'Les affiches', 'la page, en plus grand', 'L’affiche reprend la page de la brochure : même photographie, même couleur, même éclat. Il ne reste que le nom, la date et l’heure.',
            [('affiches', 'Trois affiches côte à côte : Kéza, Louve Majeure et Noémie Karval')]),
        ('film', 'Le site', 'de l’agenda à la place réservée', 'La couleur vue sur l’affiche se retrouve sur la page du concert. On filtre par style, on écoute un extrait, on choisit son tarif et on réserve sans quitter la page.',
            [('site', 'Le site : le menu de l’agenda, le filtre par style, la page d’un concert puis la réservation de deux places')]),
        ('image', 'Les visuels web', 'l’affiche, à chaque format', 'Le titre très haut, la couleur et l’éclat de l’affiche passent à la publication, à la story et à la newsletter. Un complet ou un appel à bénévoles suit les mêmes règles qu’une soirée.',
            [('reseaux', 'Cinq téléphones côte à côte : stories, publications et newsletter de La Soute')]),
        ('signes', 'Sur place', 'du billet à la porte', 'Le hublot du logo devient celui de la porte. Les billets reprennent la couleur de chaque soirée, les bracelets servent au week-end Lame de fond et à l’équipe.',
            [('mur bord', 'hall.webp', 'Le hall', 'Le hall : une porte jaune percée d’un hublot, un kakémono de la saison et le nom de la grande salle peint au mur'), ('moitie bord', 'billets.webp', 'Les billets', 'Des billets de concert alignés, chacun à la couleur de sa soirée'), ('moitie bord', 'bracelets.webp', 'Les bracelets', 'Trois bracelets tissés : pass 2 soirs, vendredi 26 mars et équipe 26/27')]),
    ],
    'comme': ('Culture', 'Brochure de saison'),
    'planche': ('Les supports posés sur une table au soleil : affiche, brochure fermée et doubles pages', 'une saison complète',
        [('Identité', 'Logo, symbole, couleurs, règles d’usage'), ('Brochure de saison', 'A5, 32 pages'), ('Affiches', 'Une pour la saison, une par soirée'), ('Site internet', 'Agenda, fiches concerts, billetterie'), ('Visuels web', 'Publications, stories, newsletter'), ('Supports sur place', 'Billets, bracelets, signalétique, kakémono')]),
    # le même projet, abordé par son site quand on vient de la page Sites (/projets/la-soute/site/)
    'vue_site': {'cov': 'site-cover', 'couv': 'Un ordinateur portable ouvert sur le site de La Soute, dans une pièce bleu nuit éclairée par l’écran', 'se': 'Le site avant la scène', 'rub': 'sites', 'quoi': 'Site internet et billetterie', 'comme': ('Sites', 'Site sur mesure'),
        'ctx': 'Une salle de concerts dans un ancien entrepôt du port, dix-huit rendez-vous d’octobre à juin. Le site prolonge la brochure : la même couleur par soirée, le même hublot, et la réservation en plus.',
        'ordre': ['Le site', '+', 'L’identité', 'Les pages', 'Les affiches'],
        'plus': [('comparer', 'Sur téléphone', 'deux gestes pour réserver', 'La page du concert reprend l’affiche en plein écran. Le choix des tarifs s’ouvre par-dessus, le total se calcule à mesure et le bouton reste sous le pouce.',
            [('tel-concert', 'Le concert', 'La page du concert de Louve Majeure sur téléphone'), ('tel-reserver', 'La réservation', 'Le choix des tarifs sur téléphone : un plein tarif, un tarif réduit, 26 euros')])]},
 },
 'gros-temps': {
    'titre': 'Gros Temps, site internet d’une auberge · Studio ES',
    'desc': 'Gros Temps, auberge de cinq chambres au bord d’un port : identité, site internet et réservation en ligne. Une fenêtre allumée, une chambre libre. Un projet Studio ES, basé en Bretagne.',
    'og': 'La page d’accueil est la façade de l’auberge, ce soir. Une fenêtre allumée, c’est une chambre libre.',
    'mots': 'site internet, auberge, hôtel, réservation en ligne, identité visuelle, site sur mesure, Bretagne',
    'rub': 'sites', 'nom': 'Gros Temps', 'se': 'Une fenêtre, une chambre', 'cat': 'Auberge de bord de mer', 'quoi': 'Site internet et réservation',
    'couv': 'Un ordinateur portable ouvert sur le site de Gros Temps, dans une pièce rouge laine : la façade de l’auberge, de nuit, trois fenêtres allumées',
    'ctx': 'Cinq chambres et une table au bout d’un quai. Le site tient dans une image : la façade, telle qu’elle est ce soir. Une fenêtre allumée, c’est une chambre libre.',
    'meta': [('Lieu', 'Auberge de cinq chambres'), ('Intervention', 'Identité, site, réservation'), ('Discipline', 'Direction artistique, 3D, développement'), ('Livrables', 'Identité, site internet, espace de l’aubergiste')],
    'rubriques': [
        ('film', 'Le site', 'de la façade à la chambre', 'On touche une fenêtre allumée, la caméra s’en approche. On essuie la buée, la chambre apparaît. On réserve, et la fenêtre s’éteint pour les suivants.',
            [('site', 'Sur l’ordinateur : la fenêtre de la chambre 3, la buée essuyée, la réservation de Zoé, puis la façade avec une fenêtre de moins')]),
        ('comparer', 'La vitre', 'on essuie pour regarder dedans', 'Le numéro, la disponibilité et le menu du soir sont écrits au doigt sur la vitre. Un geste suffit pour voir la chambre derrière.',
            [('vitre', 'La buée', 'La vitre embuée de la chambre 3, avec « libre ce soir » écrit au doigt'), ('chambre', 'La chambre', 'La même vitre à moitié essuyée : la chambre en lambris apparaît derrière')]),
        ('signes', 'L’identité', 'le nom dans les ardoises', 'Le nom se lit sur le toit, en ardoises plus claires. Dehors, le bleu de la nuit et de la pluie. Dedans, un rouge de laine, l’orange d’une lampe et une lettre ronde.',
            [('large bord', 'toit.webp', 'Le nom', 'Gros Temps, écrit en ardoises claires dans le toit de l’auberge'), ('couleur', '#8A2D1D', 'Rouge laine', ''), ('plein', 'sansita.svg', 'Sansita', 'Réserver, écrit en Sansita', '#FFB45F'), ('bord', 'doigt.webp', 'Le doigt', 'Libre ce soir, écrit au doigt dans la buée'), ('bord', 'fenetre.webp', 'La fenêtre', 'La fenêtre allumée de la chambre 3, entre ses volets')]),
        ('film', 'Le temps', 'la façade suit la météo', 'Pluie, tempête, brume, éclaircie : le ciel change avec le jour choisi, les fenêtres allumées aussi. Sur la vitre de la salle, le mot de l’auberge s’accorde au temps.',
            [('temps', 'La façade sous la pluie, dans la tempête, dans la brume, puis par une éclaircie, avec une phrase différente à chaque fois')]),
        ('comparer', 'Côté Odile', 'l’aubergiste tient sa maison', 'Odile touche une fenêtre pour l’éteindre ou l’allumer. Elle écrit son mot du jour au doigt sur son téléphone, et on le lit sur la vitre de la salle.',
            [('ecrire', 'Elle écrit', 'Fest-noz au bourg à 21 h, écrit au doigt sur l’écran du téléphone'), ('lire', 'On lit', 'Le même mot sur la vitre de la salle, vu de la rue')]),
    ],
    'comme': ('Sites', 'Site sur mesure'),
    'planche': ('Six téléphones posés sur une table rouge laine : la façade, une chambre libre, la vitre essuyée, la réservation, la table du soir et le mot d’Odile', 'une maison entière dans un téléphone',
        [('Identité', 'Nom, couleurs, caractères, écriture'), ('Site internet', 'Façade, chambres, table, venir'), ('Réservation', 'Chambres et table, jour par jour'), ('Espace de l’aubergiste', 'Chambres prises, mot du jour')]),
 },
 'atrium': {
    'titre': 'Atrium, saison culturelle 2025/2026 · Studio ES',
    'desc': 'Atrium, saison culturelle 2025/2026 : couverture, brochure de saison et bâche grand format pour un lieu de spectacle. Un projet Studio ES, basé en Bretagne.',
    'og': 'Un ciel rose et bleu, deux silhouettes : la même image sur la brochure et sur la bâche.',
    'mots': 'brochure de saison, bâche, lieu de spectacle, saison culturelle, mise en page, Bretagne',
    'rub': 'culture', 'nom': 'Atrium', 'se': 'Un ciel pour la saison', 'cat': 'Lieu de spectacle', 'quoi': 'Saison culturelle 2025/2026',
    'couv': 'Deux brochures de l’Atrium au soleil d’une fenêtre : la couverture, deux silhouettes devant un ciel rose et bleu, et le dos bleu nuit',
    'ctx': 'Un lieu de spectacle et sa saison 2025/2026 : une brochure à mettre en page et une bâche pour l’annoncer sur place.',
    'meta': [('Lieu', 'Atrium, lieu de spectacle'), ('Intervention', 'Saison culturelle 2025/2026'), ('Discipline', 'Direction artistique, mise en page'), ('Livrables', 'Brochure de saison, bâche')],
    'rubriques': [
        ('image', 'La couverture', 'deux silhouettes, un ciel', 'Une femme et un enfant se tiennent la main devant un ciel qui passe du bleu au rose. Le nom du lieu et l’année s’y posent en blanc.',
            [('couverture', 'Une pile de brochures de l’Atrium sur un fond rose, la couverture au ciel rose et bleu')]),
        ('signes', 'L’identité', 'le bleu de la nuit', 'Un bleu nuit pour les titres et les aplats, tiré du haut de l’image. Un caractère rond et très gras pour les spectacles, une italique fine pour les compagnies.',
            [('large', 'titre.webp', 'Le titre', 'Le songe d’une nuit d’été, compagnie Théâtre du prisme'), ('couleur', '#1F2B51', 'Bleu nuit', ''), ('plein logo', 'symbole.webp', 'Le symbole', 'Une arche et cinq rayons', '#1F2B51'), ('bord', 'ciel.webp', 'Le ciel', 'Détail de l’image de saison'), ('bord', 'edito.webp', 'L’aplat', 'Edito, titre blanc posé sur un aplat')]),
        ('image', 'La composition', 'un spectacle par page', 'La photographie en tête, la date dans l’image, puis le titre au centre. Durée, tarif et distribution suivent, toujours au même endroit.',
            [('compo', 'La brochure ouverte sur deux spectacles, Le songe d’une nuit d’été et Vive')]),
        ('image', 'La bâche', 'la couverture en grand format', 'La même image, agrandie pour le lieu. Le nom et la saison se lisent de loin.',
            [('bache-g', 'La bâche de la saison 2025/2026 tendue sur un grand mur rose, avec une passante devant')]),
    ],
    'comme': ('Culture', 'Brochure de saison'),
    'planche': ('Les supports posés sur une table au soleil : le visuel en grand, la brochure fermée et ouverte', 'une brochure, une bâche',
        [('Brochure de saison', 'A5, couverture et pages intérieures'), ('Pages de spectacle', 'Un modèle pour toute la saison'), ('Bâche', 'La couverture en grand format')]),
 },
 'pierceval-tattoo': {
    'titre': 'Pierceval Tattoo, site internet et prise de rendez-vous · Studio ES',
    'desc': 'Pierceval Tattoo, studio de tatouage et de piercing à Scaër : identité, site internet, prise de rendez-vous et carte cadeau en ligne. Un projet Studio ES, basé en Bretagne.',
    'og': 'Trente ans de métier et un premier site : rendez-vous, galerie et carte cadeau, aux couleurs du studio.',
    'mots': 'site internet, tatoueur, pierceur, prise de rendez-vous en ligne, carte cadeau, identité visuelle, Scaër, Finistère',
    'rub': 'sites', 'nom': 'Pierceval Tattoo', 'nomh': 'Pierceval<br>Tattoo', 'se': 'Un premier site après trente ans', 'cat': 'Tatouage et piercing', 'quoi': 'Site internet',
    'couv': 'Un ordinateur portable ouvert sur le site de Pierceval Tattoo, dans une pièce couleur prune éclairée par l’écran',
    'ctx': 'Un studio de tatouage et de piercing ouvert depuis trente ans, sans site internet : les rendez-vous se prenaient par téléphone et sur Instagram.',
    'meta': [('Client', 'Pierceval Tattoo, Scaër'), ('Intervention', 'Identité, site internet'), ('Discipline', 'Direction artistique, rédaction, développement'), ('Livrables', 'Site, prise de rendez-vous, carte cadeau')],
    'rubriques': [
        ('film', 'Le site', 'du salon à l’écran', 'Le site reprend l’aubergine, le rose et le mélange d’une écriture grasse et d’une italique fine : les clients reconnaissent le studio dès la première page.',
            [('site', 'Le site parcouru sur un ordinateur portable : les deux métiers, la galerie et ses filtres, la prise de rendez-vous, la carte cadeau')]),
        ('film', 'Le rendez-vous', 'cinq étapes, sans téléphoner', 'Le tatouage et le piercing ne se réservent pas de la même façon : chacun a son propre parcours. Le calendrier ne propose que les jours ouverts.',
            [('rdv', 'Une demande de piercing complète : le bijou, le jour, l’heure, les coordonnées, le récapitulatif puis l’envoi')]),
        ('film', 'La carte cadeau', 'de l’achat au comptoir', 'On choisit le montant, on écrit un mot, la carte se remplit à mesure. Elle arrive aussitôt en PDF, puis le studio vérifie son numéro au comptoir.',
            [('cadeau', 'Une carte cadeau de 100 euros composée en ligne : le montant, les prénoms, le petit mot, puis la carte prête à télécharger')]),
        ('signes', 'L’identité', 'le rose sur l’aubergine', 'Le badge du studio, avec ses deux machines et sa date, existait sur la vitrine et les cartes. Le site en garde les couleurs et ajoute un trait, celui de l’oreille à percer.',
            [('large plein', 'titre.webp', 'Le titre', 'Tatouage et piercing en caractère gras, depuis 1995 en italique fine', '#351D3A'), ('bord', 'couleurs.svg', 'Quatre couleurs', 'Encre, aubergine, rose et peau'), ('plein logo', 'badge.webp', 'Le badge', 'Le badge du studio : deux machines à tatouer croisées dans un cercle', '#E68DCA'), ('bord', 'trait.webp', 'Le trait', 'Une oreille dessinée d’un trait rose, avec les points de perçage'), ('plein', 'chiffres.webp', 'Les chiffres', '100 euros, en chiffres étroits et très hauts, sur la carte cadeau', '#351D3A')]),
        ('comparer', 'Sur téléphone', 'le menu sous le pouce', 'Une version pensée à part pour le téléphone : un menu en six lignes, toujours à portée de pouce, et des rubriques qui se lisent d’une main.',
            [('tel-menu', 'Le menu', 'Le menu du site sur téléphone : réalisations, rendez-vous, carte cadeau, suivi des soins, questions, contact'), ('tel-soins', 'Les soins', 'Le suivi de cicatrisation sur téléphone : où en est la peau et les gestes du jour')]),
    ],
    'comme': ('Sites', 'Site sur mesure'),
    'planche': ('Les écrans du site et les cartes imprimées, posés sur une table couleur prune : accueil, rendez-vous, carte cadeau, vues sur téléphone, cartes de visite', 'un site et ses cartes',
        [('Site internet', 'Rendez-vous, galerie, carte cadeau, soins'), ('Vérification des cartes', 'Une page installée sur le téléphone du studio'), ('Référencement local', 'Fiche du studio, textes, données structurées'), ('Cartes imprimées', 'Carte de visite et carte cadeau'), ('Kit de stories', 'Treize visuels pour annoncer le site')]),
 },
 'fill': {
    'titre': 'Fill, marque, site internet et espace client · Studio ES',
    'desc': 'Fill, service de communication externalisée : nom, identité, site internet, outils en ligne et espace client. Un projet Studio ES, basé en Bretagne.',
    'og': 'Un fil relie tout : le logo, les créations accrochées à l’accueil et l’espace où chaque pièce se valide.',
    'mots': 'création de marque, nom, logo, site internet, espace client, simulateur de prix, communication externalisée, Bretagne',
    'rub': 'sites', 'nom': 'Fill', 'se': 'Un nom, un fil, un service', 'cat': 'Communication externalisée', 'quoi': 'Marque, site et espace client',
    'couv': 'Un ordinateur portable ouvert sur le site de Fill, dans une pièce lavande éclairée par l’écran',
    'ctx': 'Beaucoup de communes et d’entreprises n’ont pas le temps de tenir leur communication. Fill s’en charge chaque mois, à prix connu. Il fallait un nom, une marque et un endroit où tout se passe.',
    'meta': [('Projet', 'Fill, développé par Studio ES'), ('Intervention', 'Nom, identité, site, espace client'), ('Discipline', 'Direction artistique, design, développement'), ('Livrables', 'Marque, site, outils en ligne, plateforme')],
    'rubriques': [
        ('film', 'Le site', 'trois lignes, une affiche', 'Les créations pendent à un fil. En descendant, trois lignes de mail deviennent une affiche, puis une story, puis une publication : le service se comprend en le regardant travailler.',
            [('site', 'Le site parcouru sur un ordinateur portable : les créations accrochées au fil, puis un mail qui devient l’affiche d’une fête du port')]),
        ('signes', 'La marque', '« fil », puis « fill »', 'Deux lettres pleines, puis deux « l » tracés d’un seul fil : le nom se lit deux fois. Le fil tient aussi les supports, avec des pinces en bois.',
            [('large plein', 'titre.webp', 'Le titre', 'Votre communication, sans perdre le fil : caractère très gras, puis italique fine', '#F8F5F2'), ('bord', 'couleurs.svg', 'Quatre couleurs', 'Sable, noir, lavande et corail'), ('logo', 'logo.webp', 'Le logo', 'Le logo Fill : « fi » en noir, un « l » lavande et un « l » corail tracés d’un seul fil'), ('bord', 'corde.webp', 'Le fil', 'Une affiche orange tenue par une pince en bois sur une corde corail'), ('bord', 'supports.webp', 'Les supports', 'Une affiche et une publication accrochées au fil de l’accueil')]),
        ('film', 'Le prix', 'il se compose à la main', 'On touche un support, il s’accroche au fil. Le nombre d’unités monte, la formule et le prix suivent, sans coordonnées à laisser.',
            [('mois', 'La composition d’un mois : une lettre, une story, une actualité et un kakémono s’accrochent au fil, le total passe de 5 à 14 unités')]),
        ('film', 'L’espace client', 'trois pièces à valider', 'Les épreuves attendent sur la corde. Un bouton pour valider, un autre pour corriger, puis les demandes en cours et les rendez-vous à prévoir.',
            [('espace', 'L’espace client d’une commune : deux pièces validées, un reportage accepté, les demandes en cours puis les dates à prévoir')]),
        ('comparer', 'Sur téléphone', 'tout tient dans la main', 'Le site et l’espace client gardent les mêmes gestes sur petit écran : lire, valider ou corriger.',
            [('tel-accueil', 'Le site', 'L’accueil de Fill sur téléphone'), ('tel-espace', 'L’espace client', 'Trois pièces à valider dans l’espace client, sur téléphone')]),
    ],
    'comme': ('Sites', 'Site sur mesure'),
    'planche': ('Les écrans de Fill posés sur une table lavande : accueil, exemples, formules, espace client et vues sur téléphone', 'une marque et sa plateforme',
        [('Marque', 'Nom, logo, couleurs, caractères'), ('Site internet', 'Offre, formules, exemples, méthode'), ('Outils en ligne', 'Estimation, bilan, calendrier'), ('Espace client', 'Demander, valider, suivre')]),
 },
 'kerlaouen': {
    'titre': 'Kerlaouen, outil de prêt de matériel pour un club nautique · Studio ES',
    'desc': 'Un outil de prêt pour un club nautique : 120 paddles, combinaisons et gilets suivis depuis un téléphone, de la sortie au retour et à la révision. Conception, identité et développement par Studio ES, en Bretagne.',
    'og': 'On touche ce qui part, puis le nom. Orange, la pièce est en mer. Vert, tout est rentré.',
    'mots': 'outil sur mesure, application web, prêt de matériel, club nautique, association, suivi des révisions, design d’interface, Bretagne',
    'rub': 'outils', 'nom': 'Kerlaouen', 'se': 'Qui a le 42 ?', 'cat': 'Club nautique', 'quoi': 'Prêt de matériel',
    'couv': 'Un téléphone posé sur un disque orange, dans une pièce bleu pétrole : six pièces sorties, les noms de ceux qui les ont prises et la grille des paddles',
    'ctx': 'Cent vingt paddles, combinaisons et gilets, prêtés depuis un local au bord de l’eau. L’outil répond à la question qui revient toute la journée : qui a quoi, et depuis quand.',
    'meta': [('Lieu', 'Club nautique'), ('Intervention', 'Identité, écrans, développement'), ('Discipline', 'Conception, design d’interface'), ('Livrables', 'Application, étiquettes numérotées')],
    'rubriques': [
        ('comparer', 'Le cahier', 'le 42 a pris l’eau', 'Une ligne mouillée, et la combinaison 42 n’est plus à personne. À l’écran, chaque pièce garde son numéro et le prénom de celle ou celui qui l’a prise.',
            [('avant', 'Avant', 'Le cahier de prêt du club, taché d’eau : la ligne de la combinaison 42 est illisible, quelqu’un a écrit en rouge « qui a le 42 ??? »'), ('avec', 'Avec l’outil', 'Les combinaisons sur le téléphone : la 42, en orange, est prise par Nolwenn')]),
        ('film', 'Le prêt', 'les numéros, puis le nom', 'On touche ce qui part, puis le nom. Le paddle, la combinaison et le gilet passent en orange, et le compteur suit.',
            [('pret', 'Paddle 8, combinaison 48 et gilet 88 touchés l’un après l’autre, prêtés à Gaëlle Riou : le compteur passe de six à neuf pièces sorties')]),
        ('signes', 'L’identité', 'un numéro, une couleur', 'Le numéro collé sur la combinaison est celui de l’écran, dans le même caractère large. L’orange ne dit qu’une chose : la pièce est sortie.',
            [('large bord', 'grille.webp', 'La grille', 'Les combinaisons 41 à 50 en carreaux blancs, la 42 et la 45 en orange avec un prénom'), ('bord', 'couleurs.svg', 'Cinq couleurs', 'Encre pétrole, orange, vert d’eau, gris de mer et blanc'), ('bord', 'compteur.webp', 'Le compteur', 'Six sortis sur fond orange, tout est rentré sur fond vert d’eau'), ('bord', 'etats.webp', 'Les états', 'Trois carreaux : à la base en blanc, en mer en orange, à contrôler avec une bande sombre'), ('bord', 'numero.webp', 'L’étiquette', 'Le numéro 42 en blanc sur fond pétrole, en Archivo large')]),
        ('film', 'Le retour', 'l’orange s’efface', 'Chacun rend tout d’un coup, ou pièce par pièce. À la dernière, l’écran passe au vert : tout est rentré, on peut fermer le local.',
            [('retour', 'Titouan, Nolwenn puis Malo rendent leur matériel : le compteur descend de six à zéro et l’en-tête passe au vert, tout est rentré')]),
        ('film', 'La révision', 'chaque pièce a sa date', 'Le matériel à contrôler est signalé avant d’être prêté. Une fois la vérification faite, la date suivante se calcule.',
            [('revision', 'Quatre pièces à réviser, contrôlées une par une, jusqu’à l’écran vert : rien à réviser')]),
    ],
    'comme': ('Outils', 'Un outil sur mesure'),
    'planche': ('Quatre téléphones et une planche d’étiquettes numérotées posés sur une table bleu pétrole : l’accueil, un prêt en cours, les révisions, tout est rentré', 'du téléphone à la combinaison',
        [('Application', 'Prêter, rendre, réviser, chercher'), ('Identité', 'Couleurs, caractère, compteur'), ('Étiquettes', 'Les numéros à coller, de 1 à 120'), ('Mise en route', 'Le matériel et les noms déjà saisis')]),
 },
 'flouz': {
    'titre': 'flouz., application de budget personnel · Studio ES',
    'desc': 'flouz., application de budget personnel pensée pour le téléphone : nom, logotype, écrans et développement. Un projet Studio ES, basé en Bretagne.',
    'og': 'Une application de budget pour le téléphone : les dépenses du mois, le budget calculé à partir de l’épargne, une saisie en trois gestes.',
    'mots': 'application mobile, budget personnel, design d’interface, logotype, développement, Bretagne',
    'rub': 'outils', 'nom': 'flouz.', 'se': 'Un budget dans la main', 'cat': 'Budget personnel', 'quoi': 'Application mobile',
    'couv': 'Un téléphone posé sur un disque jaune, dans une pièce violette : le budget du mois de mai, dépensé et restant',
    'ctx': 'Tenir son budget demande souvent un tableur, et du temps. flouz. tient dans le téléphone : ce qui est dépensé, ce qu’il reste et ce qu’on met de côté se lisent sans calcul.',
    'meta': [('Projet', 'Application de budget personnel'), ('Intervention', 'Nom, identité, écrans, développement'), ('Discipline', 'Direction artistique, design d’interface'), ('Livrables', 'Marque et application installable')],
    'rubriques': [
        ('film', 'Le mois', 'une jauge par dépense', 'Chaque catégorie montre ce qui est dépensé et ce qu’il reste. Plus bas, une courbe reprend les six derniers mois.',
            [('tableau', 'Le tableau de bord sur téléphone : cinq catégories et leurs jauges, puis la courbe du logement, du loyer et de l’électricité')]),
        ('signes', 'La marque', 'un mot et un point', 'Le nom vient de l’argot, comme on parle d’argent entre amis. Le point jaune le termine, et le jaune revient dans l’application sur ce qu’il faut regarder.',
            [('large bord', 'titre.webp', 'Le nom', 'Le mot flouz en blanc sur fond violet, suivi d’un point carré jaune'), ('bord', 'couleurs.svg', 'Quatre couleurs', 'Bleu nuit, violet, jaune et vert'), ('bord', 'icone.webp', 'L’icône', 'L’icône de l’application : le logotype sur un carré bleu nuit aux coins arrondis'), ('bord', 'pictos.webp', 'Les catégories', 'Six pictogrammes ronds : logement, quotidien, sorties, transport, abonnements, santé'), ('bord', 'jauges.webp', 'Les jauges', 'Trois jauges : logement à 91 %, transport à 73 %, quotidien à 20 %')]),
        ('film', 'Le budget', 'à l’endroit et à l’envers', 'On fixe un montant par catégorie, ou on part de ce qu’on veut épargner. Dans ce cas, l’application calcule ce qu’il reste et propose une répartition.',
            [('budget', 'Le budget du mois, puis le budget inversé : le revenu et l’épargne se saisissent, le reste à allouer se recalcule')]),
        ('film', 'Une dépense', 'trois gestes suffisent', 'Le montant, la catégorie, et la dépense rejoint la liste du jour.',
            [('saisie', 'Une dépense de 12,50 € saisie au clavier, rangée dans les sorties, puis ajoutée en tête de liste')]),
    ],
    'comme': ('Outils', 'Un outil'),
    'planche': ('Six écrans de flouz. posés sur une table violette : tableau de bord, budget, budget inversé, objectifs, semaine et saisie', 'une marque et son application',
        [('Marque', 'Nom, logotype, icône, couleurs'), ('Budget', 'Par catégorie, ou calculé à l’envers'), ('Épargne', 'Objectifs et rythme mensuel'), ('Application', 'Installée sur le téléphone')]),
 },
 'plateforme-interne': {
    'titre': 'Pli, outil de gestion pour artisans et indépendants · Studio ES',
    'desc': 'Pli, application de gestion pour un atelier de menuiserie : clients, devis, chantiers et paiements réunis. Nom, identité, écrans et développement par Studio ES, en Bretagne.',
    'og': 'Un outil de gestion qui dit chaque matin par quoi commencer : relances écrites, devis signés en ligne, chantiers suivis étape par étape.',
    'mots': 'outil de gestion, application web, devis, relances, suivi de chantier, artisan, indépendant, Bretagne',
    'rub': 'outils', 'nom': 'Pli', 'se': 'Le bureau dans la poche', 'cat': 'Artisans et indépendants', 'quoi': 'Outil de gestion',
    'couv': 'Un téléphone posé sur un support, dans une pièce rouge : le programme du mercredi 13 janvier et la première chose à faire',
    'ctx': 'Dans un atelier de menuiserie, le suivi des clients tient sur des devis imprimés, des post-its et une bonne mémoire. Pli réunit tout et donne chaque matin la première chose à faire.',
    'meta': [('Pour qui', 'Artisans, indépendants, petites équipes'), ('Intervention', 'Nom, identité, écrans, développement'), ('Discipline', 'Direction artistique, conception, développement'), ('Livrables', 'Marque et application web')],
    'rubriques': [
        ('comparer', 'La relance', 'du papier à l’écran', 'Un devis attend une réponse depuis neuf jours. Pli le signale et prépare le message : il reste à le relire.',
            [('avant', 'Avant', 'Un devis imprimé de 7 800 €, annoté au stylo rouge : relancer'), ('avec', 'Avec Pli', 'La relance du même devis, déjà écrite, sur un téléphone')]),
        ('film', 'Le matin', 'cinq choses, dans l’ordre', 'Une seule carte rouge dit par quoi commencer. On relit le message, on l’envoie, et la tâche suivante s’affiche.',
            [('relance', 'Le téléphone au réveil, le programme du jour, puis la relance lue, envoyée d’un appui long et pliée comme une lettre')]),
        ('signes', 'La marque', 'une bande de papier', 'Une bande pliée trois fois dessine le p, et le même ruban suit l’avancée d’un chantier. Besley porte les titres et les montants, Libre Franklin le reste.',
            [('large bord', 'titre.webp', 'Le logo', 'Le logo Pli : trois lettres faites d’une bande de papier rouge dont l’envers est rose'), ('bord', 'couleurs.svg', 'Six couleurs', 'Encre, rouge, rose, jaune, bleu et crème'), ('bord', 'chiffres.webp', 'Besley', 'Un montant, 4 330 €, et le mot signé, en caractères Besley'), ('bord', 'pictos.webp', 'Les repères', 'Six pictogrammes : programme, clients, devis, argent, veille, message'), ('bord', 'ruban.webp', 'Le ruban', 'Le ruban d’un chantier : contact, visite, devis, acompte, puis fabrication')]),
        ('film', 'Le chantier', 'une étape après l’autre', 'Quand l’acompte arrive, le ruban avance et la suite s’affiche. Les devis se composent ligne par ligne, et le client signe en ligne.',
            [('devis', 'L’acompte de Léa Fournier fait avancer son chantier, puis le devis d’une bibliothèque est complété, envoyé et signé')]),
        ('film', 'Au bureau', 'tout sur un écran', 'Sur ordinateur, la liste reste à gauche et le détail à droite : les clients, les comptes, les annonces repérées pendant la nuit.',
            [('bureau', 'Pli sur un ordinateur portable : la relance envoyée, la liste des clients, les comptes du mois puis deux annonces à étudier')]),
    ],
    'comme': ('Outils', 'Un outil sur mesure'),
    'planche': ('Les écrans de Pli posés sur une table rouge : programme, comptes, annonces et clients sur ordinateur, trois vues sur téléphone', 'une marque et son outil',
        [('Marque', 'Nom, logo, couleurs, caractères'), ('Suivi', 'Clients, chantiers, devis signés en ligne'), ('Envois', 'Relances, factures, demandes d’avis'), ('Application web', 'Téléphone et ordinateur')]),
 },
}

def _f_img(slug, n, alt, tailles='(max-width:860px) 92vw, 60vw', tot=False):
    b = 'projets/%s/img/%s' % (slug, n); w, h = taille('/%s.webp' % b)
    return '<img src="/%s.webp" srcset="/%s-900.webp 900w, /%s.webp %dw" sizes="%s" alt="%s" width="%d" height="%d" %s decoding="async">' % (b, b, b, w, tailles, alt, w, h, 'fetchpriority="high"' if tot else 'loading="lazy"')

def _f_cadre(slug, fmt, L):
    if fmt == 'comparer':
        return ''.join('<figure class="fp-s bord"><span class="im">%s</span><figcaption class="lab"><b>%s</b></figcaption></figure>' % (_f_img(slug, n, alt, '(max-width:860px) 46vw, 30vw'), lab) for n, lab, alt in L)
    if fmt == 'image': return _f_img(slug, L[0][0], L[0][1])
    if fmt == 'film':
        n, alt = L[0]; r = '/projets/%s/mo/%s' % (slug, n)
        return '<video muted loop playsinline preload="none" poster="%s.webp" aria-label="%s" data-mo><source src="%s.mp4" type="video/mp4"></video>' % (r, alt, r)
    h = ''
    for t in L:
        coul = t[0] == 'couleur'; c = t[1] if coul else t[4] if len(t) > 4 else ''
        dessin = '' if coul else '<img src="/projets/%s/img/%s" alt="%s" loading="lazy" decoding="async">' % (slug, t[1], t[3])
        h += '<figure class="fp-s %s"%s><span class="im">%s</span><figcaption class="lab"><b>%s</b>%s</figcaption></figure>' % ('co' if coul else t[0], ' style="--c:%s"' % c if c else '', dessin, t[2], '<small>%s</small>' % t[1] if coul else '')
    return h

def _fr(t):
    """espaces insécables devant les deux-points et dans les guillemets ; « rendez-vous » ne se coupe pas"""
    return re.sub(r'rendez-vous', '<span class="nw">rendez-vous</span>', re.sub(r' ([:;?!»])', '\u00a0\\1', t).replace('« ', '«\u00a0'))

def fiche(slug, vue=None):
    f = dict(FICHES[slug]); chemin = 'projets/' + slug + ('/' + vue if vue else '')
    if vue:  # le même projet, abordé par une autre rubrique du site : autre ordre, même contenu, adresse de référence inchangée
        v = f['vue_' + vue]; R0 = {r[1]: r for r in f['rubriques']}
        f.update({k: v[k] for k in ('se', 'rub', 'quoi', 'comme', 'ctx', 'cov', 'couv')}); f['rubriques'] = [r for o in v['ordre'] for r in (v['plus'] if o == '+' else [R0[o]])]
    rub, contact_t, g = _RUB[f['rub']]; R = f['rubriques']; n = len(R)
    # teintes en alternance depuis le contact (noir) : autres projets clair, livrables noir, rubriques, puis contexte
    T = ['u-noir' if (n - i) % 2 == 0 else 'u-papier' for i in range(n)]
    ctx = '<div class="w cs-b"><p class="pv-c">%s</p><dl class="cs-m">%s</dl></div>' % (_fr(f['ctx']), ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in f['meta']))
    r = '/projets/%s/img/' % slug
    h = ('<section class="sec feuille cs-hs u-noir" data-dark aria-labelledby="h1"><div class="w">'
         '<p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/%s/">%s</a></p>'
         '<div class="cs-hero fp-h%s"><span class="im"><picture><source media="(max-width:860px)" srcset="%s-43.webp"><source media="(max-aspect-ratio:13/10)" srcset="%s-m.webp">'
         '<img src="%s.webp" alt="%s" fetchpriority="high" decoding="async"></picture></span>'
         '<span class="lab"><h1 class="d" id="h1">%s<span class="it">%s</span></h1></span><span class="lab-d"><small>%s</small><em>%s</em></span></div></div>%s</section>') % (
        f['rub'], rub, ' long' if 'nomh' in f else '', *[r + f.get('cov', 'cover')] * 3, f['couv'], f.get('nomh', f['nom']), f['se'], f['cat'], f['quoi'], '' if T[0] == 'u-noir' else ctx)
    if T[0] == 'u-noir': h += '<section class="sec feuille cs-ct u-papier" aria-label="Le projet en bref">%s</section>' % ctx
    h += '<div class="cs-pile" style="--n:%d">' % n
    for i, (fmt, t, se, p, L) in enumerate(R):
        h += ('<section class="cs-f %s"%s style="--k:%d;--x:%.3f;--xm:%d" aria-labelledby="c%d"><span class="cs-o" aria-hidden="true">%s</span><div class="cs-fi%s"><div class="cs-tx"><h2 class="d" id="c%d" style="--l:%d">%s<span class="it">%s</span></h2><p>%s</p></div>'
              '<div class="fp-v v-%s">%s</div></div></section>') % (T[i], ' data-dark' if T[i] == 'u-noir' else '', i, i / max(1, n - 1), i % 3, i + 1, t, ' inv' if i % 2 else '', i + 1, max(9, len(t)), t, _fr(se), _fr(p), fmt, _f_cadre(slug, fmt, L))
    h += '</div>'
    alt, sous, li = f['planche']
    h += ('<section class="sec feuille fp-l u-noir" data-dark aria-labelledby="t-sp"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-sp">Les livrables<span class="it">%s</span></h2></div></div>'
          '<div class="fp-p rv"><picture><source media="(max-width:860px)" srcset="%splanche-m.webp">%s</picture></div>'
          '<ul class="fp-li rv">%s</ul><p class="fp-co rv"><button type="button" class="bt" data-comme="%s|%s|%s">Demander un projet similaire %s</button></p></div></section>') % (
        sous, r, _f_img(slug, 'planche', alt, '92vw'), ''.join('<li><b>%s</b><span>%s</span></li>' % (_fr(b), _fr(x)) for b, x in li), f['comme'][0], f['comme'][1], f['nom'], ar())
    h += ('<section class="sec feuille cs-vo u-papier" aria-labelledby="t-vo"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-vo">Autres projets<span class="it">%s</span></h2></div></div>'
          '<div class="rail rv" role="region" aria-label="Autres projets">%s</div><p class="sc-ac rv"><a class="bt ct" href="/metiers/%s/">Voir %s %s</a></p></div></section>') % (
        'Des lieux, des saisons' if f['rub'] == 'culture' else 'Sites et outils',
        ''.join('<a class="rc" href="%s"><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></a>' % (pj_url(s, f['rub']), pj_img(s, True), PROJETS[s][0], PROJETS[s][1])
                for s in pj_liste(*(('culture',) if f['rub'] == 'culture' else ('sites', 'outils')), sauf=slug)),
        f['rub'], {'culture': 'la culture', 'sites': 'les sites', 'outils': 'les outils'}[f['rub']], ar())
    h += contact_r(contact_t, g)
    url = 'https://studioes.fr/projets/%s/' % slug
    ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "CreativeWork", "@id": url + "#projet", "name": f['titre'].split(' · ')[0], "url": url, "inLanguage": "fr-FR", "image": url + "img/og.jpg",
        "creator": {"@id": "https://studioes.fr/#studio"}, "keywords": f['mots'], "description": f['desc']},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Studio ES", "item": "https://studioes.fr/"}, {"@type": "ListItem", "position": 2, "name": rub, "item": "https://studioes.fr/metiers/%s/" % f['rub']}, {"@type": "ListItem", "position": 3, "name": f['nom'], "item": url}]}]}, ensure_ascii=False)
    page(chemin, f['titre'], f['desc'], url, AG(h), ld=ld, og='projets/%s/img/og.jpg' % slug)
