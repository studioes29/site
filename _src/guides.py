# ---------- Guides : une question que Google affiche, une réponse avec de vrais prix (30 déc. 2026) ----------
# Relus par Ewen le 30 déc. 2026 : ouverts à Google. Un seul lien, « Guides », en pied de page ; aucun lien dans les pages du site. GUIDES_ESSAI = True les referme.
_GU = []
GUIDES_ESSAI = False
def _g(s):
    s = s.replace("'", '’')
    s = re.sub(r' ([:;?!€%»])', r'&nbsp;\1', s).replace('« ', '«&nbsp;')
    return re.sub(r'(\d) (\d{3})', r'\1&nbsp;\2', s)
_GCSS = ('<style>.gu ul{margin:0 0 1.1em;padding:0;list-style:none;max-width:44em}.gu li{display:flex;justify-content:space-between;gap:24px;padding:12px 0;border-bottom:1px solid rgba(20,20,20,.12);font-size:16px;line-height:1.45}'
         '.gu li b{white-space:nowrap;font-weight:600}.gu .et li{display:block}.gu figure{margin:0 0 1.4em}.gu figure img{display:block;width:100%;max-width:760px;height:auto;border-radius:18px}.gu figcaption{margin-top:10px;font-size:14px;opacity:.65}'
         '.gu .cg-a a:not(.bt){color:inherit;text-decoration:underline;text-underline-offset:3px}.gu .rep{font-size:clamp(19px,1.7vw,25px);line-height:1.4;max-width:34em}</style>')
def _prix(L): return '<ul>' + ''.join('<li><span>%s</span><b>%s</b></li>' % (_g(a), _g(b)) for a, b in L) + '</ul>'
def _pts(L): return '<ul class="et">' + ''.join('<li><b>%s</b> %s</li>' % (_g(a), _g(b)) for a, b in L) + '</ul>'
def _p(*L): return ''.join('<p>%s</p>' % _g(x) for x in L)
def _fig(src, alt, leg):
    w, h = taille(src); return '<figure><img src="%s" alt="%s" width="%d" height="%d" loading="lazy"><figcaption>%s</figcaption></figure>' % (src, _g(alt), w, h, _g(leg))
def guide(slug, h1, it, court, desc, arts, qr, og=''):
    som = ''.join('<li><a href="#%s">%s</a></li>' % (_ancre(t), _g(t)) for t, _ in arts)
    txt = ''.join('<section class="cg-a" id="%s"><h2>%s</h2>%s</section>' % (_ancre(t), _g(t), c) for t, c in arts)
    url = 'https://studioes.fr/guides/%s/' % slug
    h = ('<section class="sec feuille cg-h u-noir" data-dark aria-labelledby="h1"><div class="w"><p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/guides/">Guides</a></p>'
         '<h1 class="d" id="h1" style="font-size:clamp(42px,6.2vw,104px)">%s<span class="it">%s</span></h1></div></section>'
         '<section class="sec feuille cg-f gu u-papier" aria-label="Réponse"><div class="w cg-g"><nav class="cg-s" aria-label="Sommaire"><p>Sommaire</p><ol>%s</ol></nav><div class="cg-t">%s</div></div></section>') % (_g(h1), _g(it), som, txt)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": (h1 + ' ' + it).strip(), "description": desc, "url": url, "inLanguage": "fr", "datePublished": "2026-12-30", "author": {"@type": "Person", "name": "Ewen Soupault"}, "publisher": {"@type": "Organization", "name": "Studio ES", "url": "https://studioes.fr/"}},
        ld_faq([(q, a) for q, a in qr])]}
    if re.search('[\u2013\u2014]', h): raise SystemExit('Tiret long ou demi-cadratin dans un guide')
    page('guides/' + slug, court + ' · Studio ES', desc, url, _GCSS + AG(h + faq([(_g(q), _g(a)) for q, a in qr])) + contact_p, ld=json.dumps(ld, ensure_ascii=False))
    _GU.append((slug, h1, it, qr))
    if GUIDES_ESSAI: en_essai('guides/' + slug)

guide('prix-brochure-saison-culturelle', 'Combien coûte une brochure', 'de saison culturelle ?', 'Prix d’une brochure de saison culturelle',
 'Prix d’une brochure de saison culturelle : 1 490 € jusqu’à 28 pages chez Studio ES, ce qui fait varier le montant et ce qu’il faut prévoir en plus.', [
 ('La réponse courte', '<p class="rep">%s</p>' % _g('Chez Studio ES, la conception et la mise en page d’une brochure de saison coûtent 1 490 € jusqu’à 28 pages. Au-delà, chaque cahier de 4 pages ajoute 180 €.')
   + _p('L’impression n’est pas comprise : elle se règle à votre imprimeur, et dépend surtout du tirage et du papier.')
   + _fig('/projets/la-soute/img/cover.webp' if os.path.exists(os.path.join(RACINE, 'projets/la-soute/img/cover.webp')) else '/projets/la-soute/img/cover-800.webp', 'Brochure de saison de La Soute', 'La Soute, saison culturelle 2026/2027.')),
 ('Trois exemples chiffrés', _prix([('Brochure de 24 pages', '1 490 €'), ('Brochure de 36 pages, soit deux cahiers de plus', '1 850 €'), ('Brochure de 24 pages et déclinaisons de dix événements', '2 980 €')])
   + _p('Les déclinaisons sont les supports qui servent toute l’année : l’affiche de la saison, le programme de poche et, pour chaque spectacle, une affiche, une publication, une story, une bannière et un visuel pour écran.')),
 ('Ce qui fait varier le prix', _pts([('Le nombre de pages.', 'Une brochure se fabrique par cahiers de 4 pages. Passer de 26 à 28 pages ne change rien, passer de 28 à 30 en ajoute quatre.'),
   ('L’état des contenus.', 'Des textes relus et des photos en bonne définition font gagner des jours. Des informations qui changent en cours de route en coûtent.'),
   ('L’univers graphique.', 'Reprendre une identité existante n’est pas le même travail que créer celle de la saison.'),
   ('Le nombre de relectures.', 'Demandez combien d’allers-retours sont compris. Chez nous, deux par support.')])),
 ('Ce qu’il faut prévoir en plus', _pts([('L’impression.', 'Demandez le prix à deux tirages différents : l’écart est souvent plus faible qu’on ne le croit.'),
   ('Les photos des compagnies.', 'Elles sont en général fournies avec leur crédit, à reproduire tel quel.'),
   ('Le reste de l’année.', 'Une fois la brochure imprimée, il reste chaque date à annoncer. C’est le poste le plus souvent oublié dans un budget de saison.')])),
 ('Quand s’y prendre', _p('Pour une saison qui ouvre en septembre, l’idéal est de lancer la brochure entre mars et mai. Comptez quatre semaines entre l’envoi de vos éléments et le fichier prêt à imprimer, relectures comprises, puis le délai de l’imprimeur.')),
 ('Comparer deux devis', _p('Un devis se compare à contenu égal. Vérifiez quatre lignes : le nombre de pages, les relectures comprises, le suivi du bon à tirer avec l’imprimeur, et la remise des fichiers.', 'Tous nos prix sont sur la page <a href="/tarifs/">Tarifs</a>, et la page <a href="/metiers/culture/">Culture</a> permet de composer une saison pour en voir le montant.')),
 ], [('Peut-on commander les déclinaisons sans la brochure ?', 'Oui. Elles coûtent 1 490 € pour la saison et dix événements, puis 75 € par événement supplémentaire.'),
     ('Une commune peut-elle payer par bon de commande ?', 'Oui. Un bon de commande suffit, et la facture est déposée sur Chorus Pro.'),
     ('Faut-il un graphiste pour une petite brochure ?', 'Pas toujours. Un programme plié en trois se fait bien avec un modèle. À partir d’une dizaine de spectacles, la mise en page, les crédits et les fichiers d’impression demandent un vrai savoir-faire.')])

guide('prix-photographe-concert', 'Combien coûte un photographe', 'de concert ou de festival ?', 'Prix d’un photographe de concert ou de festival',
 'Prix d’un photographe de concert : 350 € la soirée, 550 € la journée ou le jour de festival chez Studio ES. Ce qui est compris et ce qu’il faut vérifier.', [
 ('La réponse courte', '<p class="rep">%s</p>' % _g('Chez Studio ES, une soirée ou une demi-journée coûte 350 €. Une journée entière ou un jour de festival coûte 550 €.')
   + _p('La prise de vue, le traitement des images, le trajet et les droits d’utilisation sont compris. La sélection arrive sous trois jours.')
   + _fig('/p/matmatah-10.jpg' if os.path.exists(os.path.join(RACINE, 'p/matmatah-10.jpg')) else '/p/t/matmatah-10.webp', 'Matmatah en concert', 'Matmatah.')),
 ('Trois exemples chiffrés', _prix([('Un concert, un soir', '350 €'), ('Un concert, avec une sélection livrée le soir même', '500 €'), ('Un festival de deux jours', '1 100 €')])),
 ('Ce qui se cache derrière le prix', _p('Pour deux heures de concert, il faut compter autant de tri, puis le traitement de chaque image gardée : corriger une lumière rouge, garder le grain d’une salle sombre, recadrer sans perdre la scène.', 'Un tarif très bas veut souvent dire que ce travail n’est pas fait, ou que les droits seront facturés ensuite.')),
 ('Les quatre points à vérifier', _pts([('Les droits.', 'Pour quels usages, pendant combien de temps ? L’affiche de l’année suivante est-elle comprise ?'),
   ('Le délai.', 'Une image publiée le lendemain sert davantage qu’une galerie reçue trois semaines plus tard.'),
   ('Le nombre d’images.', 'Une sélection resserrée vaut mieux que quatre cents photos à trier.'),
   ('L’accord des artistes.', 'Certains limitent la prise de vue aux trois premiers morceaux ou demandent à valider les images. C’est à l’organisateur de s’en assurer avant la date.')])),
 ('Préparer la soirée', _pts([('Avant.', 'Envoyez l’horaire de passage, le plan du site et le contact de la régie.'), ('Sur place.', 'Prévoyez un accès au bord de scène, et aux coulisses si vous en voulez des images.'), ('Après.', 'Dites ce qui sera publié en premier : ces images-là se traitent d’abord.')])),
 ('Voir des reportages', _p('Matmatah, Gaël Faye, La Fouine, Les Petites Folies : les galeries sont sur la page <a href="/metiers/photographie/">Photographie</a>.')),
 ], [('Combien de photos reçoit-on ?', 'Une sélection resserrée plutôt qu’un nombre : seules les images qui comptent sont gardées, chacune traitée une à une.'),
     ('Le déplacement est-il facturé en plus ?', 'Non, le trajet est compris dans les 350 € et les 550 €.'),
     ('Un partenaire peut-il régler le reportage ?', 'Oui. Un partenaire du festival peut commander la journée, recevoir les images qui montrent son soutien, et laisser la galerie complète à l’organisateur.')])

guide('creer-une-affiche-de-spectacle', 'Comment créer une affiche', 'de spectacle ?', 'Comment créer une affiche de spectacle',
 'Créer une affiche de spectacle qui se lit de loin : une seule image, la hiérarchie des informations, les formats, les mentions et les fichiers pour l’imprimeur.', [
 ('La réponse courte', '<p class="rep">%s</p>' % _g('Une image, un titre, une date. Tout le reste se lit de près. Si l’on ne comprend pas l’affiche depuis le trottoir d’en face, elle a un élément de trop.')
   + _fig('/projets/la-petite-scene/img/cover-800.webp', 'Affiches de La Petite Scène', 'La Petite Scène, saison 2026/2027.')),
 ('Choisir une seule image', _p('Prenez une photo où l’on comprend le spectacle sans légende : un geste, un objet, un visage. Une photo de groupe sur fond noir se ressemble d’une compagnie à l’autre.', 'Demandez le fichier d’origine à la compagnie. Pour une affiche A3, il faut au moins 3 500 pixels sur le petit côté. Une image récupérée sur un réseau social sera floue une fois imprimée.')),
 ('Classer les informations', _pts([('De loin :', 'le titre et la date.'), ('À deux mètres :', 'le lieu, l’heure, le genre du spectacle.'), ('De près :', 'les tarifs, la réservation, les crédits et les logos.')]) + _p('Trois tailles de texte suffisent. À la cinquième, plus rien ne ressort.')),
 ('Rendre le titre lisible', _p('Posez le texte sur une zone calme ou sur un aplat de couleur, jamais sur un visage ni sur un fond chargé. Vérifiez en réduisant l’affiche à la taille d’un timbre : le titre doit encore se lire.')),
 ('Ne rien oublier', _pts([('Les crédits', 'de la photo et de la compagnie, tels qu’ils sont fournis.'), ('Les logos', 'demandés par vos partenaires, à la même hauteur, en bas.'), ('La mention', '« Ne pas jeter sur la voie publique » sur les tracts, et le nom de l’imprimeur.'), ('L’âge conseillé et la durée,', 'souvent la première question des familles.')])),
 ('Préparer le fichier', _p('Un imprimeur attend un PDF au format final, avec 3 mm de fond perdu de chaque côté, des images à 300 points par pouce et les textes à 5 mm du bord au moins.', 'Prévoyez en même temps les autres formats : une publication verticale, une story, la bannière du site et l’écran du hall. Les refaire au dernier moment prend plus de temps que l’affiche.')),
 ('Faire seul ou déléguer', _p('Pour une date isolée, un modèle bien choisi suffit. Pour une saison, l’enjeu est que toutes les affiches se reconnaissent entre elles. Nous déclinons une saison de dix événements pour 1 490 €, avec tous les formats : voir la page <a href="/metiers/culture/">Culture</a>.')),
 ], [('Quel format choisir pour une affiche de spectacle ?', 'L’A3 (29,7 x 42 cm) pour les commerces et les lieux publics, le 40 x 60 cm pour les vitrines, le 120 x 176 cm pour les panneaux d’affichage.'),
     ('Peut-on utiliser une image faite par une intelligence artificielle ?', 'Oui, mais une vraie photo du spectacle dit au public ce qu’il va voir. Relisez aussi chaque lettre : ces outils inventent encore des textes.'),
     ('Combien de temps avant la date faut-il afficher ?', 'Trois semaines pour une date locale, davantage si la billetterie ouvre plus tôt.')])

# la liste des guides : trois grandes cartes du site (image découpée par ses deux encoches), la réponse courte dans l'encoche du haut
_GI = {'prix-brochure-saison-culturelle': ('/projets/la-soute/img/carte.webp', 'jusqu’à 28 pages', '1 490 €', '50% 50%', 'Ce qui fait varier le prix, trois exemples chiffrés et le bon moment pour s’y mettre.'),
  'prix-photographe-concert': ('/p/matmatah-1.jpg', 'la soirée', '350 €', '50% 30%', 'Ce qui est compris, les droits, les délais et la préparation de la soirée.'),
  'creer-une-affiche-de-spectacle': ('/projets/la-petite-scene/img/affiches.webp', 'le format courant', 'A3', '50% 50%', 'Choisir l’image, classer les informations, préparer le fichier pour l’imprimeur.')}
_gl = ''.join('<a class="rc gd" href="/guides/%s/" aria-label="%s"><span class="im"><img src="%s" alt="" style="object-position:%s" decoding="async"></span><span class="lab"><b>%s <i>%s</i></b><span>%s</span></span><span class="lab-d"><small>%s</small><em>%s</em></span></a>' % (
    a, _g(b + ' ' + c), _GI[a][0], _GI[a][3], _g(b), _g(c).replace('de ', 'de&nbsp;'), _g(_GI[a][4]), _g(_GI[a][1]), _g(_GI[a][2])) for a, b, c, _ in _GU)
page('guides', 'Guides : prix et conseils · Studio ES', 'Combien coûte une brochure de saison, un photographe de concert, comment créer une affiche de spectacle : les réponses de Studio ES, avec ses prix.', 'https://studioes.fr/guides/',
 _GCSS + '<style>.gds{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.5vw,24px)}'
 'html body .rc.gd{--f:12px;--r:20px;width:auto!important;aspect-ratio:auto;height:clamp(560px,50vw,760px);border-radius:30px!important;display:block;text-decoration:none}'
 '.rc.gd .lab{width:88%;padding:20px 22px calc(var(--f) + 14px) calc(var(--f) + 14px)!important}.rc.gd .lab b{font-size:clamp(27px,2.5vw,40px);line-height:.98;text-wrap:balance}'
 '.rc.gd .lab b i{display:block;font-family:Urbanist,system-ui,sans-serif;font-weight:300;font-size:.74em;line-height:1.12;letter-spacing:-.025em;margin-top:.22em}.rc.gd .lab>span{font-size:15px;line-height:1.42;margin-top:12px;max-width:26em}'
 '.rc.gd .lab-d{position:absolute;right:0;top:0;z-index:2;text-align:right;padding:calc(var(--f) + 6px) calc(var(--f) + 10px) 14px 20px}.rc.gd .lab-d small{display:block;font-size:13.5px;line-height:1.2;opacity:.7}'
 '.rc.gd .lab-d em{display:block;font-style:normal;font-family:"Bricolage Grotesque",system-ui,sans-serif;font-weight:800;font-size:clamp(26px,2.4vw,38px);letter-spacing:-.05em;line-height:1.05;white-space:nowrap}'
 'html body .rc.gd .im img{filter:none!important}@media(hover:hover){.rc.gd:hover .im img{transform:scale(1.045)}}@media(max-width:860px){.gds{grid-template-columns:minmax(0,1fr)}html body .rc.gd{width:100%!important;height:560px}.rc.gd .lab b{font-size:30px}.rc.gd .lab-d em{font-size:30px}}</style>'
 + AG('<section class="mh rh u-noir dk" data-dark aria-labelledby="h1"><div class="w"><p class="fil"><a href="/">Studio ES</a><span>/</span><span>Guides</span></p><h1 class="d" id="h1">Guides<span class="it">' + _g('les prix, et comment s’y\u00a0prendre') + '</span></h1></div></section>'
 '<section class="sec feuille u-papier" aria-label="Les guides"><span class="fg" style="right:-2vw;bottom:-.3em;font-size:calc(var(--fg-t) * .72)" aria-hidden="true">Combien</span><div class="w"><div class="gds">' + _gl + '</div></div></section>') + contact_p)
if GUIDES_ESSAI: en_essai('guides')
