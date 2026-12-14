/* Calendrier de communication, février 2027 à janvier 2028.
   m : mois (0 = février 2027) · p : projet · c : canal · by : qui produit
   t : titre · d : description · l : en lien avec · k : indicateur · r : rétroplanning (semaines) · ref : preuve */
window.MOIS = ["Février","Mars","Avril","Mai","Juin","Juillet","Août","Septembre","Octobre","Novembre","Décembre","Janvier"];
window.ANNEE = [2027,2027,2027,2027,2027,2027,2027,2027,2027,2027,2027,2028];
window.PROJETS = {
  festival:{n:"Festival de Cornouaille", c:"Festival"},
  kenleurenn:{n:"Kenleurenn", c:"Kenleurenn"},
  mod:{n:"MOD", c:"MOD"},
  kernekiz:{n:"P’tit Bal Kernekiz", c:"P’tit Bal"},
  asso:{n:"L’association, à l’année", c:"Association"}
};
window.CANAUX = {print:"Imprimé", num:"Site, réseaux, lettre", presse:"Presse", billet:"Billetterie et boutique", terrain:"Sur le terrain", pilot:"Pilotage"};
window.QUI = {moi:"Produit en interne", duo:"Avec l’équipe", presta:"Prestataire coordonné"};
window.TEMPS = {
  0:{p:"asso", t:"Prise de poste à la mi-février"},
  4:{p:"kenleurenn", t:"Kenleurenn", s:"Repère 2026 : 6 et 7 juin. Dates 2027 à confirmer."},
  5:{p:"festival", t:"Festival de Cornouaille, 104e édition", s:"Repère 2026 : 23 au 26 juillet. Dates 2027 à confirmer."},
  8:{p:"mod", t:"MOD #5", s:"Repère 2026 : 16 au 18 octobre. Dates 2027 à confirmer."},
  11:{p:"kernekiz", t:"P’tit Bal Kernekiz, 5e édition", s:"Repère 2027 : samedi 16 janvier. Date 2028 à confirmer."}
};
window.ACTIONS = [
/* Février */
{m:0,p:"asso",c:"pilot",by:"moi",t:"Tour de l’équipe, des référents bénévoles, de la billetterie et de la boutique",d:"Deux semaines pour comprendre qui fait quoi, quels supports existent et ce qui coince aujourd’hui.",l:"Direction, référents bénévoles, billetterie, boutique",k:"Un état des lieux d’une page remis à la direction"},
{m:0,p:"asso",c:"num",by:"moi",t:"État des lieux du site, des réseaux et de la lettre d’information",d:"Accès, statistiques de départ, rubriques à mettre à jour pour 2027.",k:"Des chiffres de référence fixés pour l’année"},
{m:0,p:"asso",c:"pilot",by:"moi",t:"Calendrier annuel et budget de communication présentés à la direction",d:"Cette page devient le document de travail : dates réelles, montants, priorités arbitrées.",l:"Direction",k:"Calendrier et budget validés avant le 1er mars"},
{m:0,p:"festival",c:"print",by:"presta",t:"Affiche 2027 : plan de déploiement",d:"Troisième volet de la trilogie inspirée des bijoux de Pierre Toulhoat. Formats, quantités, lieux d’affichage et déclinaisons numériques.",l:"Agence en charge du visuel, imprimeur, afficheurs",r:[2,2,1,2,3],ref:"ellipse"},
{m:0,p:"kernekiz",c:"pilot",by:"moi",t:"P’tit Bal Kernekiz : bilan de la 4e édition",d:"Fréquentation, ce qui a porté, ce qui manquait : de quoi préparer la 5e édition dès l’automne.",l:"Organisateurs du bal, billetterie"},
/* Mars */
{m:1,p:"festival",c:"num",by:"moi",t:"Site : passage des pages en édition 2027",d:"Programmation, lieux, concours, infos pratiques. Les pages 2026 sont archivées, pas supprimées.",k:"Aucune page datée 2026 en navigation"},
{m:1,p:"festival",c:"presse",by:"duo",t:"Annonce des premiers noms",d:"Un communiqué, une publication par artiste, la billetterie en lien direct. Rythme à caler sur la programmation.",l:"Attachée de presse, direction artistique"},
{m:1,p:"festival",c:"num",by:"moi",t:"Kanan-Chanter : installer la création dans l’année",d:"Première création de la cellule de production, carte blanche à Annie Ebrel. Une série de contenus sur le travail en cours, plutôt qu’une seule annonce.",l:"Direction, équipe artistique",ref:"reportages"},
{m:1,p:"kenleurenn",c:"print",by:"presta",t:"Kenleurenn : affiche et programme",d:"Mêmes informations sur l’affiche, le programme et le site : horaires, lieux, tarifs, gratuité des spectacles de rue.",l:"Graphiste, imprimeur",r:[1,2,1,1,2]},
{m:1,p:"kenleurenn",c:"billet",by:"duo",t:"Kenleurenn : ouverture de la billetterie des spectacles scéniques",d:"Une annonce, un lien, les tarifs lisibles en une ligne.",l:"Billetterie"},
{m:1,p:"asso",c:"terrain",by:"moi",t:"Campagne de recrutement des bénévoles",d:"650 bénévoles font le festival. Une campagne par poste de bénévole, sur un principe simple : un poste, une phrase.",l:"Référents bénévoles",k:"Nombre de nouvelles inscriptions par pôle",ref:"recrut"},
{m:1,p:"asso",c:"num",by:"moi",t:"Lettre d’information : un rendez-vous mensuel",d:"Un gabarit, quatre rubriques, un envoi par mois, puis un par semaine en juillet.",k:"Taux d’ouverture et clics vers la billetterie",ref:"pieces"},
/* Avril */
{m:2,p:"festival",c:"print",by:"presta",t:"Programme du festival : brief et chemin de fer",d:"Les contenus sont rédigés et fournis en une fois au prestataire, pour limiter les allers-retours.",l:"Graphiste, direction artistique",r:[2,3,2,2,3],ref:"ellipse"},
{m:2,p:"festival",c:"billet",by:"duo",t:"Billetterie : trois temps forts de vente",d:"Trois relances calées sur les annonces, avec un suivi hebdomadaire des ventes par spectacle.",l:"Billetterie",k:"Ventes par spectacle, semaine après semaine"},
{m:2,p:"festival",c:"num",by:"moi",t:"Reine de Cornouaille : portraits des candidates",d:"Le parcours dure plusieurs mois : mémoire, costume, soutenance. Un portrait photo et un texte par candidate, selon le calendrier du concours.",l:"Organisation du concours",ref:"reportages"},
{m:2,p:"kenleurenn",c:"presse",by:"duo",t:"Kenleurenn : dossier de presse et invitations",d:"Les ensembles, les épreuves, les horaires, des photos libres de droits.",l:"Attachée de presse, Kenleur"},
{m:2,p:"kenleurenn",c:"num",by:"moi",t:"Kenleurenn : présentation des ensembles en lice",d:"Une publication par ensemble, avec son terroir et son costume.",l:"Ensembles, Kenleur"},
{m:2,p:"asso",c:"num",by:"moi",t:"Cercle Gradlon : page et plaquette de mécénat à jour",d:"Ce que le mécénat finance, ce que l’entreprise reçoit, comment rejoindre le cercle.",l:"Direction, mécènes"},
{m:2,p:"asso",c:"billet",by:"duo",t:"Boutique : mise en avant de la collection 2027",d:"Photos des produits, fiches à jour, relais sur le site et les réseaux.",l:"Boutique"},
/* Mai */
{m:3,p:"festival",c:"print",by:"presta",t:"Programme : bon à tirer et impression",d:"Relecture croisée, vérification des horaires et des tarifs avec la billetterie avant signature.",l:"Graphiste, imprimeur, billetterie",r:[0,0,2,2,3]},
{m:3,p:"festival",c:"terrain",by:"presta",t:"Signalétique des lieux : inventaire et commandes",d:"Scènes, espaces, guichets, accès. Ce qui se réutilise, ce qui se refait.",l:"Régie, fabricant",r:[1,2,1,3,1]},
{m:3,p:"festival",c:"presse",by:"duo",t:"Conférence de presse de programmation",d:"Dossier de presse, photos libres de droits, prises de parole préparées.",l:"Attachée de presse, présidence, direction"},
{m:3,p:"festival",c:"num",by:"moi",t:"Concours : inscriptions et règlements en ligne",d:"Une page par concours, un formulaire, les règlements à jour au même endroit.",l:"Responsables des concours"},
{m:3,p:"kenleurenn",c:"num",by:"moi",t:"Kenleurenn : la dernière ligne droite",d:"Programme heure par heure, infos pratiques, spectacles de rue gratuits mis en avant.",k:"Remplissage des deux séances scéniques"},
{m:3,p:"kenleurenn",c:"terrain",by:"duo",t:"Kenleurenn : accueil de la presse et des photographes",d:"Accréditations, emplacements, consignes de prise de vue.",l:"Attachée de presse, Théâtre de Cornouaille"},
{m:3,p:"asso",c:"pilot",by:"moi",t:"Point d’étape : budget et ventes",d:"Ce qui est engagé, ce qui reste, ce qu’il faut renforcer avant l’été.",l:"Direction"},
/* Juin */
{m:4,p:"kenleurenn",c:"terrain",by:"moi",t:"Kenleurenn : couverture du week-end",d:"Reportage photo, résultats publiés le soir même, stories en direct.",k:"Sélection photo livrée chaque soir",ref:"reportages"},
{m:4,p:"kenleurenn",c:"pilot",by:"moi",t:"Kenleurenn : bilan",d:"Fréquentation, billetterie, audience, presse. Deux pages.",l:"Billetterie, attachée de presse"},
{m:4,p:"festival",c:"print",by:"presta",t:"Diffusion du programme et affichage",d:"Un plan de diffusion par quartier et par commune, tenu avec les bénévoles.",l:"Diffuseur, référents bénévoles",r:[0,0,0,1,3]},
{m:4,p:"festival",c:"num",by:"moi",t:"Compte à rebours : une information utile par jour",d:"Lieux, scènes, concours, gratuité, accès. Une information par publication, pas de remplissage.",ref:"fdm"},
{m:4,p:"festival",c:"presse",by:"duo",t:"Dossier de presse complet et accréditations",d:"Une demande d’accréditation en ligne, une réponse sous 48 heures.",l:"Attachée de presse"},
{m:4,p:"festival",c:"num",by:"duo",t:"Cornouaille Gourmand : relais commun",d:"Les mêmes éléments de langage et les mêmes visuels des deux côtés.",l:"Quimper Bretagne Occidentale"},
{m:4,p:"festival",c:"terrain",by:"moi",t:"Kit de communication pour les partenaires, les commerçants et les artistes",d:"Visuels prêts à publier, textes courts, liens de billetterie.",l:"Partenaires, mécènes, artistes"},
{m:4,p:"asso",c:"terrain",by:"duo",t:"Brief des bénévoles de la communication",d:"Qui photographie quoi, qui publie, qui valide. Une fiche par jour de festival.",l:"Référents bénévoles"},
/* Juillet */
{m:5,p:"festival",c:"num",by:"moi",t:"Semaine du festival : publication en continu",d:"Le programme du jour chaque matin, le direct en stories, les résultats des concours le soir même.",k:"Délai entre un résultat et sa publication"},
{m:5,p:"festival",c:"terrain",by:"moi",t:"Reportage photo quotidien",d:"Une sélection livrée chaque soir à la presse, aux partenaires et aux réseaux.",l:"Photographes bénévoles",k:"Sélection du jour disponible avant minuit",ref:"reportages"},
{m:5,p:"festival",c:"presse",by:"duo",t:"Accueil de la presse sur site",d:"Point presse quotidien, photos du jour, interlocuteur unique.",l:"Attachée de presse"},
{m:5,p:"festival",c:"terrain",by:"presta",t:"Pose et suivi de la signalétique",d:"Tournée de contrôle chaque matin, remplacement dans la journée.",l:"Régie, bénévoles",r:[0,0,0,0,1]},
{m:5,p:"festival",c:"billet",by:"duo",t:"Billetterie et boutique : l’information en temps réel",d:"Complets, places restantes, horaires de guichet : la même information partout, au même moment.",l:"Billetterie, boutique"},
{m:5,p:"festival",c:"num",by:"moi",t:"Grand Défilé et Triomphe des sonneurs : le dispositif du dimanche",d:"Parcours, horaires, accès, puis les images dans l’heure.",l:"Photographes bénévoles, régie"},
{m:5,p:"festival",c:"num",by:"moi",t:"Kanan-Chanter : la création sur scène",d:"L’aboutissement de la série ouverte en mars : avant, pendant, après.",l:"Équipe artistique"},
{m:5,p:"asso",c:"terrain",by:"moi",t:"Remerciements des bénévoles, à chaud",d:"Une photo d’équipe par pôle, publiée et envoyée à chacun.",l:"Référents bénévoles"},
/* Août */
{m:6,p:"festival",c:"num",by:"moi",t:"Retour en images de l’édition",d:"Une galerie par jour, une sélection pour la presse et les partenaires.",ref:"reportages"},
{m:6,p:"festival",c:"pilot",by:"moi",t:"Bilan de communication de l’édition",d:"Fréquentation, billetterie, audience du site et des réseaux, retombées presse. Dix pages au plus.",l:"Attachée de presse, billetterie, direction",k:"Bilan remis avant la fin août"},
{m:6,p:"festival",c:"presse",by:"duo",t:"Revue de presse",d:"Classée par média et par sujet, utilisable pour les dossiers de subvention et de mécénat.",l:"Attachée de presse"},
{m:6,p:"asso",c:"num",by:"duo",t:"Questionnaire aux festivaliers et aux bénévoles",d:"Dix questions, cinq minutes. Les réponses nourrissent le calendrier suivant.",l:"Référents bénévoles, billetterie"},
{m:6,p:"asso",c:"billet",by:"duo",t:"Boutique : la suite de l’été",d:"Ce qui reste en stock, mis en avant tant que le festival est dans les têtes.",l:"Boutique"},
{m:6,p:"asso",c:"pilot",by:"moi",t:"Archivage : photos, fichiers sources, droits",d:"Tout est classé et légendé pour servir aux éditions suivantes."},
/* Septembre */
{m:7,p:"mod",c:"print",by:"presta",t:"MOD #5 : affiche et programme",d:"Défilés, expositions, conférences, ateliers : un programme qui se lit par jour.",l:"Graphiste, imprimeur",r:[1,2,1,1,2]},
{m:7,p:"mod",c:"billet",by:"duo",t:"MOD : billetterie du défilé",d:"Les séances, les tarifs et le plan d’accès au même endroit.",l:"Billetterie"},
{m:7,p:"mod",c:"num",by:"moi",t:"MOD : portraits de créateurs et d’artisans",d:"Broderie, couture, tissage : montrer les mains et les pièces avant le week-end.",l:"Créateurs, artisans",ref:"reportages"},
{m:7,p:"asso",c:"num",by:"moi",t:"Rentrée : adhésions et bénévolat à l’année",d:"Pourquoi adhérer, ce que font les bénévoles hors festival, comment s’inscrire.",l:"Référents bénévoles",ref:"recrut"},
{m:7,p:"asso",c:"pilot",by:"moi",t:"Rapport d’activité : le volet communication",d:"Chiffres, images, faits marquants, prêts pour l’assemblée générale et les financeurs.",l:"Direction"},
{m:7,p:"festival",c:"num",by:"moi",t:"Site : passage en mode « à l’année »",d:"Le festival laisse la une aux activités de l’association."},
/* Octobre */
{m:8,p:"mod",c:"presse",by:"duo",t:"MOD : presse mode, textile et patrimoine",d:"Un fichier presse spécifique, différent de celui du festival.",l:"Attachée de presse"},
{m:8,p:"mod",c:"terrain",by:"moi",t:"MOD : couverture du week-end et du défilé",d:"Reportage photo, coulisses, publication le soir même.",ref:"reportages"},
{m:8,p:"mod",c:"pilot",by:"moi",t:"MOD : bilan",d:"Fréquentation, billetterie, audience, presse. Deux pages.",l:"Billetterie, attachée de presse"},
{m:8,p:"kernekiz",c:"print",by:"presta",t:"P’tit Bal Kernekiz : affiche de la 5e édition",d:"Une affiche, ses déclinaisons numériques, un visuel pour les cercles.",l:"Graphiste, imprimeur",r:[1,2,1,1,2]},
{m:8,p:"asso",c:"pilot",by:"moi",t:"Budget de communication 2028 : première version",d:"Construit sur les dépenses réelles de 2027, poste par poste.",l:"Direction"},
{m:8,p:"asso",c:"pilot",by:"duo",t:"Consultation des prestataires d’impression pour 2028",d:"Trois devis par poste, comparés sur les mêmes quantités et les mêmes délais.",l:"Direction, imprimeurs"},
/* Novembre */
{m:9,p:"kernekiz",c:"billet",by:"duo",t:"P’tit Bal Kernekiz : ouverture des réservations",d:"Une annonce, un lien, un rappel avant les vacances de Noël.",l:"Billetterie"},
{m:9,p:"kernekiz",c:"num",by:"moi",t:"P’tit Bal Kernekiz : campagne auprès des cercles et des familles",d:"Des visuels à relayer par les cercles celtiques, une page claire sur le site.",l:"Cercles celtiques"},
{m:9,p:"festival",c:"pilot",by:"duo",t:"Identité 2028 : après la trilogie",d:"La trilogie inspirée de Pierre Toulhoat s’achève avec l’édition 2027. Cahier des charges et calendrier du prochain visuel.",l:"Direction, agence"},
{m:9,p:"asso",c:"billet",by:"moi",t:"Boutique : sélection de fin d’année",d:"Photos, fiches produits, envoi de la lettre d’information.",l:"Boutique"},
{m:9,p:"asso",c:"num",by:"moi",t:"Cercle Gradlon : bilan envoyé aux mécènes",d:"Ce que leur soutien a permis, en chiffres et en images.",l:"Direction"},
/* Décembre */
{m:10,p:"asso",c:"num",by:"moi",t:"Rétrospective de l’année en images",d:"Douze mois, quatre projets, une image par temps fort.",ref:"reportages"},
{m:10,p:"asso",c:"print",by:"moi",t:"Vœux de l’association",d:"Carte, visuel numérique, message aux bénévoles et aux partenaires.",ref:"ellipse"},
{m:10,p:"kernekiz",c:"num",by:"moi",t:"P’tit Bal Kernekiz : dernières places et infos pratiques",d:"Horaires, accès, ce qu’il faut savoir avant de venir."},
{m:10,p:"asso",c:"pilot",by:"moi",t:"Calendrier de communication 2028",d:"Même format que celui-ci, avec les dates réelles et le budget voté.",l:"Direction"},
{m:10,p:"festival",c:"presse",by:"duo",t:"Affiche 2028 : préparation du dévoilement",d:"Date, lieu, invités, communiqué, déclinaisons prêtes le jour même.",l:"Attachée de presse, agence"},
/* Janvier */
{m:11,p:"kernekiz",c:"terrain",by:"moi",t:"P’tit Bal Kernekiz : couverture de la soirée",d:"Reportage photo et publication le lendemain matin.",ref:"reportages"},
{m:11,p:"kernekiz",c:"pilot",by:"moi",t:"P’tit Bal Kernekiz : bilan de la 5e édition",d:"Une page, comparée à la 4e édition.",l:"Billetterie"},
{m:11,p:"festival",c:"num",by:"duo",t:"Dévoilement de l’affiche 2028",d:"Le premier rendez-vous de l’année avec le public et la presse.",l:"Direction, attachée de presse, agence"},
{m:11,p:"asso",c:"num",by:"moi",t:"Vœux et appel à adhésion",d:"Un message, un geste simple à faire : adhérer ou renouveler.",l:"Direction"},
{m:11,p:"asso",c:"pilot",by:"moi",t:"Bilan des douze mois",d:"Ce qui a été tenu, ce qui a glissé, ce qui change en 2028.",l:"Direction",k:"Un bilan par projet, sur une page chacun"}
];
window.ETAPES = ["Brief","Création","Bon à tirer","Fabrication","Diffusion"];
window.COURT = ["Févr.","Mars","Avril","Mai","Juin","Juil.","Août","Sept.","Oct.","Nov.","Déc.","Janv."];
