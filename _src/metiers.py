# Pages métiers de Studio ES (photographie, web, graphisme), exécuté par build.py avec ses variables.
AR = '<span class="ar"><svg class="i"><use href="#ar"/></svg></span>'
PV = '/projets/pierceval-tattoo/img/'

def entete(nom, titre, it, lead, cls='', fg='', droite='', actions='', dark=False):
    return ('<section class="mh%s"%s aria-labelledby="h1">%s<div class="w mh-g">\n  <div class="mh-t"><p class="fil"><a href="/">Studio ES</a><span>/</span><span>%s</span></p>\n'
            '  <h1 class="d" id="h1">%s%s</h1>\n  <p class="lead">%s</p>%s</div>%s\n</div></section>') % (cls, ' data-dark' if dark else '', fg, nom, titre, '<span class="it">%s</span>' % it if it else '', lead, actions, droite)

ZONE = [{"@type": "AdministrativeArea", "name": "Bretagne"}, {"@type": "Country", "name": "France"}]
ZONE_PH = ''
ZONE_WB = ''

def LD(nom, url, service, offres=()):
    g = [{"@type": "Service", "name": service, "url": url, "provider": {"@id": "https://studioes.fr/#studio"}, "areaServed": ZONE},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Studio ES", "item": "https://studioes.fr/"}, {"@type": "ListItem", "position": 2, "name": nom, "item": url}]}]
    if offres: g[0]["offers"] = [{"@type": "Offer", "name": n, "priceCurrency": "EUR", "price": str(p), "priceSpecification": {"@type": "PriceSpecification", "minPrice": p, "priceCurrency": "EUR"}} for n, p in offres]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)

def croise(titre, texte, lien, lib, img, u='u-menthe'):
    return ('<section class="sec feuille cr-f %s" aria-label="Et aussi"><div class="w croise2 rv"><a class="cr-i" href="%s" aria-label="%s"><img src="%s" alt="" loading="lazy"></a>'
            '<div class="cr-tx"><p class="pt"><i>Et aussi</i><span>Une autre discipline du studio</span></p><h2 class="d">%s</h2><p>%s</p><a class="bt" href="%s">%s %s</a></div></div></section>') % (u, lien, lib, img, titre, texte, lien, lib, ar())

def contact_m(texte, g):
    # le contact se règle sur le métier de la page : le devis s'ouvre directement sur les projets de ce métier
    h = contact_p.replace('data-est><span class="sheen"', 'data-est data-g="%s"><span class="sheen"' % g, 1)
    return h.replace('<span>Quelques choix, une estimation immédiate, puis votre demande est envoyée.</span>', '<span>%s</span>' % texte, 1)

def FG(t, st, cl=''):
    return '<span class="fg%s" style="%s" aria-hidden="true">%s</span>' % (' ' + cl if cl else '', st, t)

# ---------- Photographie : les têtes d'affiche, tous les reportages, au-delà de la scène, puis les formules ----------
bp = sect('photographie', B).split('\n')
offres_ph = '\n'.join(bp[4:44])
travaux = '\n'.join(bp[45:49])
# une sélection d'images, toutes familles confondues ; aucun reportage n'est mis en avant pour sa notoriété
SELPH = [('philippe-katerine', 'Philippe Katerine', 'Concert', '/p/philippe-katerine-2.jpg'), ('inauguration', 'Inauguration', 'Institution', '/p/inaug-digue-5.jpg'),
         ('pub-eucalyptus', 'Le Chant de l’Eucalyptus', 'Festival', '/p/pub-eucalyptus-2.jpg'), ('gael-faye', 'Gaël Faye', 'Concert', '/p/gael-faye-1.jpg'),
         ('fl-auto-photo', 'FL Auto', 'Portrait de métier', '/p/fl-auto-photo-2.jpg'), ('voeux-ph', 'Cérémonie des vœux', 'Institution', '/p/voeux-ph-2.jpg'),
         ('mentissa', 'Mentissa', 'Concert', '/p/mentissa-2.jpg'), ('forum-asso', 'Forum des associations', 'Événement', '/p/forum-asso-11.jpg')]
tetes = ''.join('<a class="ta ta%d" href="/%s/" data-r="%s"><img src="%s" alt="" loading="lazy"><span><b class="d">%s</b><small>%s</small></span></a>' % (
    i + 1, r, r, im, t, k) for i, (r, t, k, im) in enumerate(SELPH))
AUDELA = [('pub-petites-folies', 'Festivals', 'Les Petites Folies, Le Chant de l’Eucalyptus, Festidreuz', '/p/t/pub-petites-folies-2.webp'),
          ('inauguration', 'Institutions', 'Inaugurations, cérémonies des vœux, commémorations', '/p/t/voeux-ph-2.webp'),
          ('fl-auto-photo', 'Entreprises et portraits', 'Un atelier, une équipe, des gestes de métier', '/projets/fl-auto/img/photo-2.webp'),
          ('', 'Mariages', 'Des préparatifs à l’ouverture du bal, sur le vif', '/h/mariage-800.webp')]
def ad(r, t, l, im):
    o = '<a class="ad" href="/%s/" data-r="%s">' % (r, r) if r else '<a class="ad" href="#formules">'
    f = '</a>'
    return o + '<span class="ad-i"><img src="%s" alt="" loading="lazy"></span><span class="ad-l"><b class="d">%s</b><span>%s</span></span>' % (im, t, l) + f
audela = ''.join(ad(*x) for x in AUDELA)
ph_droite = '<figure class="mh-ph" aria-hidden="true"><img class="a" src="/p/helena-3.jpg" alt="" fetchpriority="high" width="825" height="1100"><img class="b" src="/p/t/voeux-ph-2.webp" alt=""><img class="c" src="/projets/fl-auto/img/photo-2.webp" alt=""></figure>'
ph_act = '<div class="mh-ac"><button type="button" class="bt" data-est data-k="evenement">Demander un devis %s</button><a class="bt ct" href="#reportages">Voir les reportages</a></div>' % AR
# la liste « Tous les reportages » est écrite dans la page (liens lisibles sans JavaScript) ; le script la redessine ensuite pour les filtres
_rs = open(os.path.join(RACINE, 'reps.js'), encoding='utf8').read(); _R = json.loads(_rs[_rs.index('['):_rs.index('];') + 1])
_KR = {'scene': 'Concert', 'public': 'Festival', 'corp': 'Événementiel et institutions'}
_rail = ''.join('<a class="rc" href="/%s/" data-r="%s"><span class="im"><img src="/p/t/%s.webp" alt="" loading="%s" decoding="async"><span class="rafale" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></span></span><span class="lab"><b>%s</b><span>%s</span><small>%d photos</small></span></a>' % (
    r['id'], r['id'], r['ph'][0], 'eager' if i < 8 else 'lazy', r['t'], _KR.get(r['k'], ''), len(r['ph'])) for i, r in enumerate(_R))
travaux = travaux.replace('aria-label="Reportages"></div>', 'aria-label="Reportages">' + _rail + '</div>', 1)
ph = entete('Photographie', 'Photographie', 'Vos moments forts, sur le vif.', 'Concerts, festivals, cérémonies, vie d’une entreprise, mariages : un reportage discret en Bretagne, sans poses ni mise en scène, puis une sélection resserrée et retouchée, prête à servir.' + ZONE_PH,
            ' u-noir mh-ph-s', FG('Photo', 'right:-2vw;font-size:calc(var(--fg-t) * 1.1)'), '', ph_act, True)
ph += '''
<section class="sec feuille ph-f u-papier" id="reportages" aria-labelledby="t-tr">
  ''' + FG('Reportage', 'right:-2vw;bottom:-.3em;--vy:-80px;font-size:calc(var(--fg-t) * .72)') + '''
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>01</i><span>Portfolio</span></p><h2 class="d" id="t-tr">Reportages<span class="it">Une sélection d’images, puis tous les reportages</span></h2></div><p class="lead">Concerts, festivals, institutions, entreprises.</p></div>
    <div class="tetes">''' + tetes + '''</div>
''' + travaux.replace('<h3 class="d">Reportages récents</h3>', '<h3 class="d">Tous les reportages</h3>').replace('id="travaux"', 'id="photographie"') + '''
</section>
<section class="sec feuille dk ad-f u-foret" data-dark id="au-dela" aria-labelledby="t-ad">
  ''' + FG('Sur le vif', 'left:-2vw;bottom:-.3em;--vy:-60px;font-family:var(--sf);font-style:italic;font-weight:300;font-size:calc(var(--fg-t) * .62)') + '''
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>02</i><span>Au-delà de la scène</span></p><h2 class="d" id="t-ad">Au-delà de la scène<span class="it">Événements, entreprises, mariages</span></h2></div><p class="lead">La même discrétion pour une inauguration, un atelier ou une journée de mariage.</p></div>
    <div class="adl">''' + audela + '''</div>
  </div>
</section>
<section class="sec feuille fo-f u-menthe" id="formules" aria-labelledby="t-fo">
  ''' + FG('Formules', 'right:-3vw;top:-.38em;--vy:-70px;font-size:calc(var(--fg-t) * .62)') + '''
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>03</i><span>Les formules</span></p><h2 class="d" id="t-fo">Les formules<span class="it">Événement, suivi annuel, mariage</span></h2></div><p class="lead">Des prix connus d’avance, modulables selon la durée. Le devis précise le reste.</p></div>
''' + offres_ph + '''
  </div>
</section>
''' + croise('Web et digital<span class="it">Le studio conçoit aussi des sites et des applications.</span>', 'Un site clair et bien référencé, ou une application qui fait gagner du temps. Et quand il faut de belles photos pour l’habiller, elles sont déjà là.', '/metiers/sites-et-outils/', 'Découvrir le web', '/projets/pierceval-tattoo/img/cover-800.webp', 'u-lilas') + '\n' + \
    contact_m('Événement, suivi annuel ou mariage : quelques choix, une estimation immédiate.', 'Photographie')
page('metiers/photographie', 'Photographe d’événement et de mariage en Bretagne · Studio ES', 'Reportages photo en Bretagne : concerts et festivals (Philippe Katerine, Gaël Faye, Matmatah), événements, entreprises, portraits et mariages. Dès 250 €.', 'https://studioes.fr/metiers/photographie/', ph, og='og-photo.jpg',
     ld=LD('Photographie', 'https://studioes.fr/metiers/photographie/', 'Reportage photo d’événement, de concert et de mariage', [('Événement', 250), ('Suivi photo annuel', 1290), ('Mariage', 1290)]))

# ---------- Web : trois projets à égalité, la vitrine, puis les offres ----------
bw = sect('web', B).split('\n')
# du 5e rang jusqu'à la note de bas de section comprise : la découpe suit le contenu, pas un nombre de lignes fixe
fin_web = next(i for i, l in enumerate(bw) if '<p class="note rv">' in l)
offres_web = '\n'.join(bw[4:fin_web + 1])
VITRINE = [
    ('pierceval', 'Pierceval Tattoo', 'Site, réservation, carte cadeau', '/projets/pierceval-tattoo/',
     'Identité et site conçus ensemble : un fond prune, un rose franc, un lettrage italique qui rappelle l’enseigne.', [
        ('Accueil', 'Les deux métiers dès l’ouverture, et la prise de rendez-vous à portée de pouce.', 'ecran', PV + 'd-hero.webp', PV + 't-hero.webp', 'piercevaltattoo.fr'),
        ('Réservation', 'Deux parcours, tatouage ou piercing : la demande arrive complète, avec le projet et les disponibilités.', 'ecran', PV + 'd-rdv-type.webp', PV + 't-rdv-type.webp', 'piercevaltattoo.fr'),
        ('Carte cadeau', 'Montant, message et destinataire choisis en ligne ; la carte arrive en PDF, prête à offrir.', 'ecran', PV + 'd-cadeau-ok.webp', PV + 't-cadeau.webp', 'piercevaltattoo.fr'),
        ('Réalisations', 'Les tatouages classés par style, pour se décider avant même d’appeler.', 'ecran', PV + 'd-real.webp', PV + 't-real.webp', 'piercevaltattoo.fr')]),
    ('soute', 'La Soute', 'Site de saison et billetterie', '/projets/la-soute/',
     'Le O de Soute devient un hublot : le même signe sert de logo, de cadre photo et de repère sur le site, la brochure et les affiches.', [
        ('Accueil', 'La saison en une phrase, le prochain concert et l’accès direct à l’agenda.', 'ecran', '/projets/la-soute/img/' + 'd-accueil.webp', '/projets/la-soute/img/' + 'm-accueil.webp', ''),
        ('Agenda', 'Toute la saison, filtrée par style et par mois, une ligne par date.', 'ecran', '/projets/la-soute/img/' + 'd-agenda.webp', '/projets/la-soute/img/' + 'm-agenda.webp', ''),
        ('Billetterie', 'Les places se choisissent par tarif sans quitter la fiche du concert.', 'ecran', '/projets/la-soute/img/' + 'd-billetterie.webp', '/projets/la-soute/img/' + 'm-billetterie.webp', ''),
        ('Menu', 'Les concerts du mois, les styles et le temps fort, dès le survol du menu.', 'ecran', '/projets/la-soute/img/' + 'd-menu.webp', '/projets/la-soute/img/' + 'm-menu.webp', '')]),
    ('fill', 'Fill', 'Marque, site et outils en ligne', '/projets/fill/',
     'Un nom qui se lit deux fois : « fil » en plein, puis un second « l » au trait. Ce fil tient les créations, relie les messages et souligne le menu.', [
        ('Accueil', 'Les créations pendent à un fil. Une bascule entre collectivité et entreprise change toute la page.', 'ecran', '/projets/fill/img/' + 'd-accueil.webp', '/projets/fill/img/' + 't-accueil.webp', 'fill.studioes.fr'),
        ('Créations', 'Plus de quarante supports à parcourir, chacun avec son prix annoncé.', 'ecran', '/projets/fill/img/' + 'd-creations.webp', '/projets/fill/img/' + 't-creations.webp', 'fill.studioes.fr'),
        ('Méthode', 'Une demande racontée en quatre messages, du premier mot à la publication.', 'ecran', '/projets/fill/img/' + 'd-fonctionnement.webp', '/projets/fill/img/' + 't-fonctionnement.webp', 'fill.studioes.fr'),
        ('Bilan', 'Une adresse suffit : le site lit les pages publiques, puis compose une publication sur un vrai rendez-vous.', 'ecran', '/projets/fill/img/' + 'd-publication.webp', '/projets/fill/img/' + 't-publication.webp', 'fill.studioes.fr')]),
    ('flouz', 'flouz.', 'Application de budget', '/projets/flouz/',
     'Une interface sombre, un seul violet pour l’essentiel : le solde, les budgets, les alertes.', [
        ('Tableau de bord', 'Le solde, le mois en cours et les dépenses épinglées sur un seul écran.', 'image', '/projets/flouz/img/tableau.webp', '', ''),
        ('Budgets', 'Chaque catégorie a sa jauge ; l’application prévient avant le dépassement.', 'image', '/projets/flouz/img/budget.webp', '', ''),
        ('Objectifs', 'Ce qu’il reste à mettre de côté chaque mois pour atteindre un objectif à temps.', 'image', '/projets/flouz/img/objectifs.webp', '', '')]),
    ('plateforme', 'Plateforme interne', 'Outil de gestion', '/projets/plateforme-interne/',
     'Une base claire, un vert d’eau pour ce qui attend une action, des cartes qui se lisent d’un coup d’œil.', [
        ('Accueil', 'Ce qui attend, dans l’ordre : la prochaine action d’abord, puis le reste.', 'ecran', '/projets/plateforme-interne/img/' + 'd-maintenant.webp', '/projets/plateforme-interne/img/' + 't-maintenant.webp', ''),
        ('Prospection', 'Chaque matin, des prospects vérifiés, un message rédigé et ses relances : il ne reste qu’à valider.', 'ecran', '/projets/plateforme-interne/img/' + 'd-prospection.webp', '/projets/plateforme-interne/img/' + 't-prospection.webp', ''),
        ('Clients', 'Du premier contact au paiement, chaque relation avance d’étape en étape.', 'ecran', '/projets/plateforme-interne/img/' + 'd-clients.webp', '/projets/plateforme-interne/img/' + 't-clients.webp', ''),
        ('Argent', 'Encaissé, attendu, à relancer : relevé automatiquement depuis la banque.', 'ecran', '/projets/plateforme-interne/img/' + 'd-argent.webp', '/projets/plateforme-interne/img/' + 't-argent.webp', '')]),
]
def scene_v(t, typ, d, m, url):
    if typ == 'ecran':
        return ('<div class="vs vs-ecran"><div class="vs-ec"><div class="wb-bar"><i></i><i></i><i></i><em>%s</em></div><div class="vs-pg"><img data-v="d" src="%s" alt="%s sur ordinateur" loading="lazy"></div></div>'
                '<div class="vs-tel"><img data-v="m" src="%s" alt="%s sur téléphone" loading="lazy"></div></div>') % (url, d, t, m, t)
    if typ == 'duo':
        return '<div class="vs vs-duo"><div class="vs-tel"><img data-v="d" src="%s" alt="%s sur téléphone" loading="lazy"></div><div class="vs-pap"><img data-v="m" src="%s" alt="%s, page de saison" loading="lazy"></div></div>' % (d, t, m, t)
    return '<div class="vs vs-img"><img data-v="d" src="%s" alt="%s" loading="lazy"></div>' % (d, t)
def vitrine():
    tabs = ''.join('<button type="button" role="tab" id="vt-%s" aria-controls="vp-%s" aria-selected="%s"%s><b>%s</b><span>%s</span></button>' % (
        k, k, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', t, l) for i, (k, t, l, _, _, _) in enumerate(VITRINE))
    pans = ''
    for i, (k, t, l, lien, da, ecr) in enumerate(VITRINE):
        fct = ''.join('<button type="button" aria-pressed="%s" data-j="%d"><b>%s</b><span>%s</span></button>' % ('true' if j == 0 else 'false', j, n, x) for j, (n, x, *_r) in enumerate(ecr))
        scenes = ''.join('<div class="vsc%s" data-j="%d"%s>%s</div>' % (' on' if j == 0 else '', j, '' if j == 0 else ' hidden', scene_v(t, typ, d, m, url)) for j, (n, x, typ, d, m, url) in enumerate(ecr))
        pans += ('<div class="vp" role="tabpanel" id="vp-%s" aria-labelledby="vt-%s"%s><div class="vp-t"><p class="vp-k">Fonctionnalités</p><div class="vp-f">%s</div>'
                 '<p class="vp-da"><b>Direction artistique</b>%s</p><a class="bt" href="%s">Voir l’étude de cas %s</a></div><div class="vp-s">%s</div></div>') % (
            k, k, '' if i == 0 else ' hidden', fct, da, lien, AR, scenes)
    return '<div class="vt" role="tablist" aria-label="Projets web">%s</div>%s' % (tabs, pans)
wb_droite = ('<div class="mh-trio" aria-hidden="true">'
             '<span class="tr-a"><span class="wb-bar"><i></i><i></i><i></i><em>piercevaltattoo.fr</em></span><span class="tr-pg"><img src="/h/hx-site.webp" alt="" width="1200" height="1499"></span></span>'
             '<span class="tr-b"><img src="/projets/la-soute/img/soute-8.webp" alt="" width="480" height="1039"></span>'
             '<span class="tr-c"><img src="/projets/flouz/img/budget.webp" alt="" width="1200" height="1600"></span></div>')
wb_act = '<div class="mh-ac"><button type="button" class="bt" data-est data-k="site">Démarrer mon site %s</button><a class="bt ct" href="#vitrine">Voir les réalisations</a></div>' % AR
wb = entete('Web', 'Web', 'Sites et applications sur mesure.', 'Sites internet, outils en ligne et applications : chaque projet part d’un besoin précis et se conçoit avec la même exigence de clarté, pour les entreprises, les lieux culturels et les collectivités.' + ZONE_WB,
            ' u-foret mh-wb-s', FG('Web', 'right:-3vw;font-size:calc(var(--fg-t) * 1.25)'), '', wb_act, True)
wb += '''
<section class="sec feuille vi-f u-menthe" id="vitrine" aria-labelledby="t-vi">
  ''' + FG('Écrans', 'left:-2vw;bottom:-.34em;--vy:-80px;font-size:calc(var(--fg-t) * .8)') + '''
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>01</i><span>Réalisations</span></p><h2 class="d" id="t-vi">Réalisations web<span class="it">Un projet, un usage</span></h2></div></div>
    <div class="vi rv">''' + vitrine() + '''</div>
  </div>
</section>
<section class="sec feuille libre dk wb-o u-foret" id="web" data-dark aria-labelledby="t-of">
  ''' + FG('Sites', 'right:-2vw;bottom:-.4em;--vx:-50px;--vy:-40px;font-size:calc(var(--fg-t) * .85)') + '''
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>02</i><span>Les offres</span></p><h2 class="d" id="t-of">Sites internet<span class="it">Écrits et mis en ligne pour vous</span></h2></div><p class="lead">Textes rédigés, référencement local, mise en ligne et une heure de prise en main compris.</p></div>
''' + offres_web.replace('<div class="sous rv"><h3 class="d">Site internet</h3><p>Textes rédigés, référencement local, mise en ligne et une heure de prise en main compris. <button type="button" class="trv" data-est data-swipe>Je ne sais pas ce qu’il me faut</button></p></div>', '<div class="sous rv"><p><button type="button" class="trv" data-est data-swipe>Je ne sais pas ce qu’il me faut</button></p></div>') + '''
    <div class="ae rv" id="apercu" aria-labelledby="t-ae">
      <link rel="stylesheet" href="/apercu.css?v=11">
      <div class="ae-g">
        <p class="pt"><i>Essai</i><span>Votre site en aperçu</span></p>
        <h3 class="d" id="t-ae">Votre site,<span class="it">avant même d’en parler.</span></h3>
        <p class="lead">À partir de votre fiche Google : vos horaires, vos avis et vos photos, mis en page comme un vrai site de la formule Essentiel, dans un style propre à votre activité.</p>
      </div>
      <div class="ae-c" aria-live="polite">
        <ol class="ae-pas" aria-label="Étapes"><li class="on">Établissement</li><li>Fiche Google</li><li>Logo</li><li>E-mail</li></ol>
        <div class="ae-e on">
          <h4>Votre établissement</h4>
          <form class="ae-f" id="ae-f1" novalidate>
            <div class="r2"><label>Nom de l’entreprise ou de l’association<input type="text" name="nom" autocomplete="organization" required></label><label>Ville<input type="text" name="ville" autocomplete="address-level2" required></label></div>
            <input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">
            <button class="bt" type="submit">Trouver ma fiche ''' + AR + '''</button>
          </form>
        </div>
        <div class="ae-e">
          <h4>Votre fiche Google</h4>
          <div class="ae-res" id="ae-res"></div>
          <button type="button" class="ae-ret" data-ret="0">Modifier la recherche</button>
        </div>
        <div class="ae-e">
          <h4>Votre logo<span class="it">pour <span id="ae-nom"></span></span></h4>
          <p class="ae-s">Facultatif : les couleurs du site en découleront.</p>
          <form class="ae-f" id="ae-f3" novalidate>
            <div class="ae-logo"><label>Ajouter votre logo<input type="file" id="ae-logo" accept="image/png,image/jpeg,image/webp,image/svg+xml"></label><span id="ae-logo-v" hidden><img alt="Votre logo"><button type="button" id="ae-logo-x">Retirer</button></span></div>
            <button class="bt" type="submit">Préparer mon aperçu ''' + AR + '''</button>
          </form>
          <button type="button" class="ae-ret" data-ret="1">Changer de fiche</button>
        </div>
        <div class="ae-e">
          <div class="ae-prog" id="ae-prog"><p><b>Lecture de votre fiche Google…</b><span>0 %</span></p><div class="bar"><i></i></div></div>
          <h4>Votre e-mail</h4>
          <form class="ae-f" id="ae-f4" novalidate>
            <label>L’aperçu s’affiche ici et vous est aussi envoyé par e-mail<input type="email" name="email" autocomplete="email" inputmode="email" required></label>
            <p class="ae-rgpd">Studio ES utilise cette adresse pour vous envoyer l’aperçu et vous recontacter à son sujet, rien d’autre. Un seul aperçu par adresse, visible 30 jours. Désinscription en un clic depuis chaque message, détails dans les <a href="/conditions/#donnees-personnelles-et-confidentialite">conditions</a>.</p>
            <button class="bt" type="submit">Voir mon aperçu ''' + AR + '''</button>
          </form>
        </div>
        <div class="ae-e ae-v" id="ae-v">
          <div class="tete"><h4>Votre site, en aperçu<span class="it">Une copie part aussi à <span id="ae-mail"></span>.</span></h4>
            <div class="act"><a class="bt" href="#web">Le commander, 490 € ''' + AR + '''</a><a class="bt ct" data-ouvrir href="#" target="_blank" rel="noopener">Ouvrir en plein écran</a></div></div>
          <div class="ae-nav"><div class="bb"><i></i><i></i><i></i><em></em></div><iframe title="Aperçu de votre site" loading="lazy"></iframe></div>
        </div>
      </div>
      <script src="/apercu.js?v=9" defer></script>
    </div>
  </div>
</section>
''' + sect('applications', B) + '\n' + croise('Photographie<span class="it">Le studio photographie aussi vos événements.</span>', 'Concerts, festivals, cérémonies, vie d’une entreprise, mariages : un reportage discret, puis une sélection resserrée et retouchée.', '/metiers/photographie/', 'Découvrir la photographie', '/p/t/matmatah-1.webp', 'u-menthe') + '\n' + \
    contact_m('Site ou application : quelques choix, une estimation immédiate.', 'Web')
page('metiers/sites-et-outils', 'Sites internet et applications en Bretagne · Studio ES', 'Sites, réservation en ligne et applications sur mesure pour les TPE, lieux culturels et collectivités de Bretagne : Pierceval Tattoo, La Soute. Dès 490 €.', 'https://studioes.fr/metiers/sites-et-outils/', wb, og='og-web.jpg',
     ld=LD('Web', 'https://studioes.fr/metiers/sites-et-outils/', 'Création de sites internet et d’applications web', [('Site Essentiel', 490), ('Site Vitrine', 990), ('Site sur mesure', 1990), ('Application', 490)]))

# ---------- Design graphique : trois familles, l'ensemble puis le détail ----------
gr_droite = ('<div class="mh-gr" aria-hidden="true"><img class="a" src="/projets/la-soute/img/affiche.webp" alt=""><img class="b" src="/projets/mjc-la-marelle/img/p1.webp" alt="">'
             '<img class="c" src="/projets/christopher-poupon/img/m-cartes.webp" alt=""></div>')
gr_act = '<div class="mh-ac"><button type="button" class="bt" data-est data-g="Design graphique">Parler de mon projet %s</button><a class="bt ct" href="#identites">Voir les projets</a></div>' % AR
gr = entete('Design graphique', 'Graphisme', 'Identités, campagnes, éditions.', 'Une direction artistique qui tient sur tous les supports : l’identité d’un lieu ou d’une marque, la campagne d’une saison, la brochure qu’on garde. Chaque projet est chiffré sur devis.',
            ' u-rose mh-gr-s', FG('Design', 'right:-2vw;font-size:calc(var(--fg-t) * 1.05)'), '', gr_act)

# ---------- cartes nuancier : une carte par projet, vers son étude de cas (ou sa galerie) ----------
# (nom, lien, vignette, couleur, ligne, nature)
IDS = [
    ('FL Auto', '/projets/fl-auto/', 'fl-auto', '#16213C', 'Garage automobile', 'Identité et signalétique'),
    ('Christopher Poupon', '/projets/christopher-poupon/', 'christopher-poupon', '#71AD6F', 'Paysagiste', 'Identité'),
    ('Maison Blé', '/projets/maison-ble/', 'maison-ble', '#B58B24', 'Boulangerie', 'Identité'),
    ('Crèche Océane', '/projets/creche-oceane/', 'creche-oceane', '#F1C155', 'Petite enfance', 'Identité et signalétique'),
    ('Laureen Boudigou', '/projets/laureen-boudigou/', 'laureen-boudigou', '#038B99', 'Avocate', 'Identité'),
    ('Mam’our et merveilles', '/projets/mam-our-et-merveilles/', 'mam-our-et-merveilles', '#3D5C49', 'Maison d’assistantes maternelles', 'Identité'),
    ('Molan Move', '/projets/molan-move/', 'molan-move', '#EE3F60', 'Événement sportif', 'Identité'),
    ('Élodie Viconte', '/projets/elodie-viconte/', 'elodie-viconte', '#3D5876', 'Photographe', 'Identité'),
    ('Pierceval Tattoo', '/projets/pierceval-tattoo/', 'pierceval-tattoo', '#2B1330', 'Studio de tatouage', 'Identité et site'),
    ('Fill', '/projets/fill/', 'fill', '#7656D6', 'Communication externalisée', 'Marque et site'),
]
CAMP = [
    ('La Soute', '/projets/la-soute/', 'la-soute', '#171A52', 'Saison culturelle', 'Saison culturelle 2026/2027'),
    ('La Marelle', '/projets/mjc-la-marelle/', 'mjc-la-marelle', '#1F4A33', 'Brochure de saison', 'Saison culturelle 2026/2027'),
    ('L’Ellipse', '/projets/ellipse-saison-2025-2026/', 'saisons-ellipse', '#E0457B', 'Saison culturelle', 'Saison culturelle 2025/2026'),
    ('Campagnes de recrutement', '/projets/campagnes-de-recrutement/', 'campagnes-de-recrutement', '#3A3631', 'Recrutement', 'Campagne'),
    ('Budget participatif', '/projets/budget-participatif/', 'budget-participatif', '#E8D41A', 'Participation citoyenne', 'Campagne'),
    ('Objectif zéro plastique', '/projets/objectif-zero-plastique/', 'objectif-zero-plastique', '#24508F', 'Environnement', 'Campagne'),
    ('Don d’organes et de sang', '/projets/don-d-organes/', 'don-d-organes', '#E0383E', 'Sensibilisation', 'Campagne'),
    ('Été sportif', '/projets/ete-sportif/', 'ete-sportif', '#6E9E62', 'Animations sportives', 'Campagne'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2025/', 'festin-d-mouettes', '#E5397B', 'Festival', 'Édition 2025'),
    ('Vœux 2025', '/projets/voeux-2025/', 'voeux-2025', '#3B6DB5', 'Vœux', 'Campagne'),
    ('Boucherie Les Fistons', '/projets/boucherie-les-fistons/', 'boucherie-les-fistons', '#6E3B22', 'Commerce', 'Campagne'),
    ('Académie des sports', '/projets/academie-des-sports/', 'academie-des-sports', '#C9E62E', 'Sport', 'Identité et campagne'),
    ('Affiches', '#r=affiches', 't/affiches-6', '#2E2B28', 'Expositions, spectacles, événements', 'Galerie'),
]
EAUSSI = [('Édition', 'Brochures, programmes, magazines, livrets.'), ('Signalétique', 'Panneaux, plaques, totems, vitrophanie.'), ('Papeterie', 'Cartes de visite, en-têtes, cartes de correspondance, invitations.'), ('Affichage', 'Affiches, kakémonos, bâches, oriflammes, grands formats.'), ('Réseaux sociaux', 'Gabarits de publications et de stories, visuels de couverture.'), ('Présentations', 'Supports de présentation, dossiers de presse, rapports.'), ('Étiquettes et emballages', 'Étiquettes, packagings, sacs.'), ('Plans et pictogrammes', 'Plans d’accès, cartes illustrées, jeux de pictogrammes.'), ('Suivi d’impression', 'Fichiers prêts pour l’imprimeur, BAT, suivi de fabrication.')]
def pk(t, i):
    nom, lien, img, c, ligne, nat = t
    gal = lien.startswith('#r=')
    src = '/p/%s.webp' % img if gal else '/p/n/%s.webp' % img
    attr = ' href="/%s/" data-r="%s"' % (lien[3:], lien[3:]) if gal else ' href="%s"' % lien
    fin = '<em>Voir la galerie</em>' if gal else ''
    return ('<a class="pk" style="--c:%s;--i:%d"%s><span class="pk-i"><img src="%s" alt="%s" loading="lazy" decoding="async" width="640" height="640"></span>'
            '<span class="pk-l"><b>%s</b><span>%s</span><small><i></i>%s</small>%s</span></a>') % (c, i, attr, src, nom, nom, ligne, nat, fin)
EA_COL = ['#2F4A5C', '#C8553D', '#8C6B3F', '#1F4A33', '#D9A441', '#3E5C76', '#A3473A', '#5B6B4E', '#2B2A28']
def eaussi(L): return '<div class="pk-g ea rv" role="list" aria-label="Et aussi">%s</div>' % ''.join('<div class="pk pk-t" role="listitem" style="--c:%s;--i:%d"><span class="pk-i"></span><span class="pk-l"><b>%s</b><span>%s</span></span></div>' % (EA_COL[i % len(EA_COL)], i, t, d) for i, (t, d) in enumerate(L))
def nuancier(L, label): return '<div class="pk-g rv" data-l="%s">%s</div>' % (label, ''.join(pk(t, i) for i, t in enumerate(L)))
def tete(n, id, titre, it, texte, k):
    return ('<div class="gr-t rv"><p class="pt"><i>%s</i><span>%s</span></p><h2 class="d" id="t-%s">%s<span class="it">%s</span></h2><div class="gr-tx"><p class="lead">%s</p>'
            '<div class="ds-ac"><button type="button" class="bt" data-est data-k="%s">Parler de mon projet %s</button></div></div></div>') % (n, titre, id, titre, it, texte, k, AR)
gr += """
<section class="sec feuille gr-f gr-identites u-papier" id="identites" aria-labelledby="t-identites">
  """ + FG('Identité', 'right:-2vw;bottom:-.3em;--vy:-80px;font-size:calc(var(--fg-t) * .72)') + """
  <div class="w">
    """ + tete('01', 'identites', 'Identités visuelles', 'Un système complet, pas seulement un logo.', 'Logotype, couleurs, typographies et règles de déclinaison : de quoi rester reconnaissable sur l’enseigne, le site, les papiers et les réseaux. Chaque carte ouvre l’étude de cas du projet.', 'identite') + """
    """ + nuancier(IDS, 'Identités visuelles') + """
  </div>
</section>
<section class="sec feuille gr-f gr-campagnes dk u-terre" id="campagnes" data-dark aria-labelledby="t-campagnes">
  """ + FG('Campagne', 'left:-2vw;bottom:-.4em;--vx:50px;--vy:-50px;font-size:calc(var(--fg-t) * .78)') + """
  <div class="w">
    """ + tete('02', 'campagnes', 'Campagnes et directions artistiques', 'Une idée, déclinée partout.', 'Festivals, saisons culturelles, événements, recrutement : un concept fort, puis l’affiche, les réseaux, l’affichage et la presse.', 'campagne') + """
    """ + nuancier(CAMP, 'Campagnes') + """
  </div>
</section>
<section class="sec feuille gr-f gr-editions u-sable" id="editions" aria-labelledby="t-editions">
  """ + FG('Et aussi', 'right:-1vw;bottom:-.38em;--vy:-60px;font-family:var(--sf);font-style:italic;font-weight:300;font-size:calc(var(--fg-t) * .78)') + """
  <div class="w">
    """ + tete('03', 'editions', 'Et aussi', 'Tout ce qui s’imprime, s’affiche ou se publie.', 'En dehors des identités et des campagnes, Studio ES conçoit aussi ces supports, seuls ou en complément d’un projet. Chaque demande est chiffrée sur devis.', 'edition') + """
    """ + eaussi(EAUSSI) + """
  </div>
</section>
<section class="sec feuille fl-f fl-c" aria-label="Fill">
  <div class="w fl-ct rv"><p>Pour une production régulière plutôt qu’un projet ponctuel, Studio ES a conçu <b>Fill</b>, un service de communication externalisée pour les communes et les entreprises.</p><div class="ds-ac"><a class="bt" href="https://fill.studioes.fr">Découvrir Fill <span class="ar"><svg class="i"><use href="#ne"/></svg></span></a><a class="bt cl" href="https://fill.studioes.fr/espace/">Espace client Fill <span class="ar"><svg class="i"><use href="#ne"/></svg></span></a><a class="bt ct" href="/projets/fill/">La conception de Fill</a></div></div>
</section>
""" + contact_m('Identité, campagne ou édition : décrivez le projet, le devis suit.', 'Design graphique')
page('metiers/graphisme', 'Design graphique en Bretagne · Studio ES', 'Identités visuelles, campagnes, éditions et signalétique pour entreprises, lieux culturels et collectivités de Bretagne. Sur devis.', 'https://studioes.fr/metiers/graphisme/', gr,
     ld=LD('Design graphique', 'https://studioes.fr/metiers/graphisme/', 'Identité visuelle, campagne et édition'))

# ---------- Offres : toutes les formules au même endroit ----------
of = entete('Offres', 'Offres', 'Prix de départ et formules.', 'Photographie, sites et applications : les formules et leurs options, avec le prix de départ, les abonnements et les durées d’engagement. Le design graphique est chiffré sur devis.', ' u-noir mh-of',
            FG('Offres', 'right:-2vw;bottom:-.42em;font-size:calc(var(--fg-t) * .95)'), '', '<div class="mh-ac of-nav"><a class="bt" href="#of-photo">Photographie ' + AR + '</a><a class="bt" href="#of-web">Sites ' + AR + '</a><a class="bt" href="#applications">Applications ' + AR + '</a><a class="bt ct" href="#of-graph">Design graphique</a></div>', True)
of += '''
<section class="sec feuille fo-f u-menthe" id="of-photo" aria-labelledby="t-op">
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>01</i><span>Photographie</span></p><h2 class="d" id="t-op">Photographie<span class="it">Événement, suivi annuel, mariage</span></h2></div><p class="lead">Un reportage ponctuel, un photographe attitré à l’année ou une journée de mariage. Livraison d’une sélection retouchée, droits d’utilisation inclus.</p></div>
''' + offres_ph + '''
  </div>
</section>
<section class="sec feuille dk wb-o u-foret" id="of-web" data-dark aria-labelledby="t-ow">
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>02</i><span>Sites internet</span></p><h2 class="d" id="t-ow">Sites internet<span class="it">Écrits et mis en ligne pour vous</span></h2></div><p class="lead">Textes rédigés, référencement local, mise en ligne et une heure de prise en main compris.</p></div>
''' + offres_web.replace('<div class="sous rv"><h3 class="d">Site internet</h3><p>Textes rédigés, référencement local, mise en ligne et une heure de prise en main compris. <button type="button" class="trv" data-est data-swipe>Je ne sais pas ce qu’il me faut</button></p></div>', '<div class="sous rv"><p><button type="button" class="trv" data-est data-swipe>Je ne sais pas ce qu’il me faut</button></p></div>') + '''
  </div>
</section>
''' + sect('applications', B) + '''
<section class="sec feuille u-rose" id="of-graph" aria-labelledby="t-og">
  <div class="w">
    <div class="sec-t rv"><div><p class="pt"><i>04</i><span>Design graphique</span></p><h2 class="d" id="t-og">Design graphique<span class="it">Sur devis, selon le projet</span></h2></div><p class="lead">Une identité, une campagne ou une édition se chiffrent après un premier échange : nombre de supports, déclinaisons, délais et impression.</p></div>
    <div class="og rv"><button type="button" class="og-c" data-est data-k="identite"><b class="d">Identité visuelle</b><span>Logo, charte, déclinaisons et signalétique.</span><em>Demander un devis ''' + AR + '''</em></button><button type="button" class="og-c" data-est data-k="campagne"><b class="d">Campagne</b><span>Concept, affiche et déclinaisons.</span><em>Demander un devis ''' + AR + '''</em></button><button type="button" class="og-c" data-est data-k="edition"><b class="d">Édition</b><span>Brochure, programme, magazine.</span><em>Demander un devis ''' + AR + '''</em></button></div>
  </div>
</section>
''' + contact_m('Quelques choix, une estimation immédiate, puis votre demande est envoyée.', '')
page('offres', 'Offres et tarifs : photo, sites et applications · Studio ES', 'Reportage photo dès 250 €, mariage, suivi annuel, sites dès 490 € en une ou plusieurs fois sans frais, applications. Graphisme sur devis.', 'https://studioes.fr/offres/', of,
     ld=LD('Offres', 'https://studioes.fr/offres/', 'Photographie, sites internet et applications', [('Événement', 250), ('Suivi photo annuel', 1290), ('Mariage', 1290), ('Site Essentiel', 490), ('Site Vitrine', 990), ('Site sur mesure', 1990), ('Application', 490)]))
