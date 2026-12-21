# Refonte 2027 : pages Culture, Photographie, Sites, Outils, Audit et Tarifs (exécuté par build.py après metiers.py et reportages.py).
# Les textes viennent du document « Site studioes.fr : textes validés ». Un prix d'entrée par service, le sur-mesure sur devis.
E = '&nbsp;€'
_entete_v1 = entete
BANDEAU = {'Culture': ('/projets/festin-d-mouettes-2025/img/cover.webp', '1&nbsp;490'), 'Photographie': ('/p/pub-petites-folies-1.jpg', '350'), 'Sites': ('/projets/pierceval-tattoo/img/cover.webp', '490'),
           'Outils': ('/projets/plateforme-interne/img/cover.webp', '490'), 'Audit': ('', '450'), 'Tarifs': ('', '')}

def entete(nom, titre, it, lead, cls='', fg='', droite='', actions='', dark=False):
    # bandeau des pages de la refonte : uniquement typographique, sur fond neutre ; le prix d'entrée termine la ligne de texte
    prix = BANDEAU[nom][1]; it = it.rstrip('.'); titre = titre.rstrip('.')
    sombre = nom in ('Photographie', 'Outils', 'Audit', 'Tarifs')
    return ('<section class="mh rh %s"%s aria-labelledby="h1"><div class="w">\n  <p class="fil"><a href="/">Studio ES</a><span>/</span><span>%s</span></p>\n'
            '  <h1 class="d" id="h1">%s%s</h1>\n  <div class="rh-b"><p class="lead">%s%s</p>%s</div>\n</div></section>') % (
        'u-noir' if sombre else 'u-papier', ' data-dark' if sombre else '', nom, titre, '<span class="it">%s</span>' % it if it else '', lead,
        ' <b>À partir de %s€.</b>' % (prix + '&nbsp;') if prix else '', actions)

FILL_LOGO = re.search(r'<svg class="fl-lg".*?</svg>', HOME, re.S).group(0).replace('class="fl-lg"', 'class="flc-lg"')

_FILL_F = re.search(r'<section class="sec feuille fl-f" id="fill".*?</section>', HOME, re.S).group(0)
def fill_f(titre, texte):
    # Fill : une feuille à part, à sa couleur, avec le même visuel que sur l'accueil
    h = re.sub(r'<h2 class="d" id="t-fill">.*?</h2>', '<h2 class="d" id="t-fill">%s</h2>' % titre, _FILL_F, flags=re.S)
    return re.sub(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % texte, h, count=1, flags=re.S)

def faq(items, n='', fill=None, u='u-papier'):
    q = ''.join('<details class="fq-i"><summary><span>%s</span><i aria-hidden="true"></i></summary><p>%s</p></details>' % x for x in items)
    return ('<section class="sec feuille fq-f ' + u + '" aria-labelledby="t-fq"><div class="w"><div class="sec-t rv"><div>'
            '<h2 class="d" id="t-fq">Questions<span class="it">fréquentes</span></h2></div></div><div class="fq-g"><div class="fq rv">%s</div></div></div></section>%s') % (q, fill_f(*fill) if fill else '')

def projets(L):
    # (titre, genre, lien, format de l'image, [(fonction, ligne, image)]) : la fonction survolée ou touchée met l'image à jour
    h = ''
    for i, (t, g, l, ar_, fx) in enumerate(L):
        h += ('<article class="pz rv%s" data-pz style="--ar:%s"><div class="pz-v"><img src="%s" alt="%s, %s : %s" loading="lazy"></div>'
              '<div class="pz-t"><h3 class="d">%s</h3><p class="pz-g">%s</p><div class="pz-f">%s</div>'
              '<a class="bt ct" href="%s">Voir l’étude de cas %s</a></div></article>') % (
            ' inv' if i % 2 else '', ar_, fx[0][2], t, g.lower(), fx[0][0].lower(), t, g,
            ''.join('<button type="button" aria-pressed="%s" data-im="%s"><b>%s</b><span><span>%s</span></span></button>' % ('true' if j == 0 else 'false', im, n, x) for j, (n, x, im) in enumerate(fx)), l, ar())
    return '<div class="pzl">%s</div>' % h

def ld_faq(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a).replace('&nbsp;', ' ')}} for q, a in items]}

def LD2(nom, url, service, offres, items):
    d = json.loads(LD(nom, url, service, offres)); d["@graph"].append(ld_faq(items)); return json.dumps(d, ensure_ascii=False)

def AG(h):
    # deux teintes (beige et noir), feuilles arrondies qui se chevauchent, grain sur chaque feuille
    return '<div class="ag">' + h + '</div>'

def suite_fill(titre, texte):
    return ('<section class="sec feuille fl-f fl-c" aria-label="Fill"><div class="w fl-ct rv"><p><b>%s</b> %s</p>'
            '<a class="bt" href="https://fill.studioes.fr/">Découvrir Fill %s</a></div></section>') % (titre, texte, ar())

def contact_r(titre, g=''):
    h = contact_p.replace('Votre projet, chiffré sous 48 heures', titre, 1).replace('<p class="lead">Réponse sous 48 h, devis gratuit et sans engagement.</p>', '', 1)
    if g: h = h.replace('data-est><span class="sheen"', 'data-est data-g="%s"><span class="sheen"' % g, 1)
    return h

def carte(titre, ds, px, inc, img, bouton, attr, pre='dès', rec=False, suf=''):
    # une offre = un billet : le corps à gauche, le talon détachable avec le prix à droite
    return ('<article class="bl rv"><div class="bl-c"><h3 class="d">%s</h3><p>%s</p><ul>%s</ul></div>'
            '<div class="bl-s"><p class="bl-p"><small>%s</small><b class="d">%s</b><span class="u">€</span><i>%s</i></p>'
            '<button type="button" class="bt sm" %s>%s %s</button><span class="bl-t" aria-hidden="true"></span></div></article>') % (
        titre, ds, ''.join('<li>%s</li>' % x for x in inc), pre, px, suf, attr, bouton, AR)

def offre(n, id, titre, it, lead, corps, u='u-papier', fg=''):
    return ('<section class="sec feuille fo-f %s%s"%s id="%s" aria-labelledby="t-%s">%s<div class="w"><div class="sec-t rv"><div>'
            '<h2 class="d" id="t-%s">%s<span class="it">%s</span></h2></div>%s</div>%s</div></section>') % (
        u, ' dk' if u == 'u-noir' else '', ' data-dark' if u == 'u-noir' else '', id, id, fg, id, titre, it, '<p class="lead">%s</p>' % lead if lead else '', corps)

def regle(id, val, mn, mx, lab, cls=''):
    # un compteur : moins, le nombre (que l'on peut aussi taper), plus
    return ('<span class="stp%s" data-stp><button type="button" data-d="-1" aria-label="Un de moins">−</button>'
            '<input id="%s" type="number" inputmode="numeric" min="%d" max="%d" value="%d" aria-label="%s">'
            '<button type="button" data-d="1" aria-label="Un de plus">+</button></span>') % (cls, id, mn, mx, val, lab)

SCRIPT_OFFRE = '<script src="/offre.js?v=12" defer></script>'

# ---------- Culture ----------
FQ_CU = [
    ('Comment se passe une commande ?', 'Vous composez votre saison ou vous nous écrivez : le devis arrive sous 48 heures. Le travail démarre à votre accord et au versement d’un acompte de 30&nbsp;%, le solde se règle à la livraison. Pour une structure publique, un bon de commande suffit et la facture est déposée sur Chorus Pro. Deux allers-retours de corrections sont compris pour chaque support.'),
    ('Quand vous contacter pour une saison qui ouvre en septembre ?', 'Le plus tôt est le mieux, idéalement entre mars et mai : cela laisse le temps de bien faire, et votre brochure part à l’impression en juillet. Si vous êtes plus tard dans l’année, écrivez-nous quand même, nous regarderons ce qui reste possible.'),
    ('Que devons-nous fournir ?', 'Ce que vous avez déjà : la programmation (titres, dates, horaires, tarifs), vos textes, les photographies avec leurs crédits, l’édito et les logos de vos partenaires. S’il manque quelque chose, nous vous le disons dès le départ.'),
    ('Quel délai entre nos éléments et le fichier prêt à imprimer ?', 'Comptez quatre semaines, vos relectures comprises.'),
    ('Travaillez-vous avec notre imprimeur ?', 'Bien sûr. Nous livrons le fichier à ses normes et suivons le bon à tirer avec lui, pour que vous n’ayez pas à faire l’intermédiaire.'),
    ('Peut-on commander les déclinaisons sans la brochure ?', 'Oui. Vous ne prenez que ce dont vous avez besoin.'),
]
GRANDS = [('La Soute', '/projets/la-soute/', '/projets/la-soute/img/cover.webp', 'Salle de spectacle', 'Identité, brochure de saison, affiches, site avec agenda et billetterie'),
          ('L’Ellipse', '/projets/ellipse-saison-2025-2026/', '/projets/ellipse-saison-2025-2026/img/cover.webp', 'Saison 2025-2026', 'Brochure de saison de 44 pages et déclinaisons')]
def _img(src):
    return src if os.path.exists(os.path.join(RACINE, src.lstrip('/'))) else src.replace('cover.webp', 'cover-800.webp')
grands = '<div class="du rv">%s</div>' % ''.join('<a class="du-c" href="%s"><span class="du-i"><img src="%s" alt="%s, %s" loading="lazy"></span><span class="du-l"><b class="d">%s</b><span>%s</span><small>%s</small></span></a>' % (
    l, _img(im), t, k.lower(), t, k, liv) for t, l, im, k, liv in GRANDS)
PETITS = [
    ('MJC La Marelle', '/projets/mjc-la-marelle/', 'mjc-la-marelle', '#1F4A33', 'Maison des jeunes et de la culture', 'Saison culturelle 26/27'),
    ('Atrium', '#r=atrium', 't/atrium-1', '#1F2A52', 'Scène de musiques actuelles', 'Saison culturelle 25/26'),
    ('L’Ellipse', '/projets/ellipse-saison-septembre-decembre-2026/', '/projets/ellipse-saison-septembre-decembre-2026/img/cover-480.webp', '#2D5C46', 'Saison septembre-décembre 2026', 'Brochure et déclinaisons'),
    ('L’Ellipse', '/projets/ellipse-saison-2024-2025/', '/projets/ellipse-saison-2024-2025/img/cover-480.webp', '#17456E', 'Saison 2024-2025', 'Brochure et déclinaisons'),
    ('L’Ellipse', '/projets/ellipse-saison-2023-2024/', '/projets/ellipse-saison-2023-2024/img/cover-480.webp', '#7A1E3E', 'Saison 2023-2024', 'Brochure et déclinaisons'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2026/', '/projets/festin-d-mouettes-2026/img/cover-480.webp', '#1F4F9E', 'Festival, édition 2026', 'Affiche, dépliant et réseaux'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2025/', '/projets/festin-d-mouettes-2025/img/cover-480.webp', '#7E1F2A', 'Festival, édition 2025', 'Affiche, bâche, dépliant et goodies'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2024/', '/projets/festin-d-mouettes-2024/img/cover-480.webp', '#3A1638', 'Festival, édition 2024', 'Affiche, programme et réseaux'),
    ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2023/', '/projets/festin-d-mouettes-2023/img/cover-480.webp', '#0E6E96', 'Festival, édition 2023', 'Identité et campagne'),
    ('Affiches', '#r=affiches', 't/affiches-6', '#2E2B28', 'Sélection', 'Galerie'),
]
def _ix(t, lien, img, coul, k, liv):
    g = lien[3:] if lien.startswith('#r=') else ''
    return '<a class="ix-r rv" href="%s"%s><b class="d">%s</b><span>%s</span><span>%s</span><span class="ix-i"><img src="%s" alt="" loading="lazy"></span></a>' % (
        '/%s/' % g if g else lien, ' data-r="%s"' % g if g else '', t, k, liv, img if img.startswith('/') else '/p/%s.webp' % img if '/' in img else '/p/n/%s.webp' % img)
index_cu = '<div class="ix">%s</div>' % ''.join(_ix(*x) for x in PETITS)
SCENE_CU = [('helena', 'Helena', '/p/t/helena-2.webp', 1), ('franglish', 'Franglish', '/p/t/franglish-5.webp', 0), ('rimk', 'Rim’K', '/p/t/rimk-1.webp', 1),
            ('matmatah', 'Matmatah', '/p/t/matmatah-10.webp', 0)]
_rc = lambda l, r, im, t, k, rare=0: '<a class="rc%s" href="%s"%s><span class="im"><img src="%s" alt="" loading="lazy" decoding="async"></span><span class="lab"><b>%s</b><span>%s</span></span></a>' % (' rare' if rare else '', l, ' data-r="%s"' % r if r else '', im, t, k)
sur_scene = ''.join(_rc('/%s/' % r, r, im, t, 'Concert', r in RARES_ART) for r, t, im, ra in SCENE_CU)

_li = lambda L: '<ul class="sn-l">' + ''.join('<li><svg class="i"><use href="#ok"/></svg>%s</li>' % x for x in L) + '</ul>'
def _col(k, titre, ds, prix, extra='', coche=False):
    # une colonne du module : toute la carte se coche, la case en haut à droite montre l'état
    return ('<div class="sn-c"><label class="sn-h"><input type="checkbox" id="sz-%s" data-b="%s"%s><span class="sn-x" aria-hidden="true"></span><b class="d">%s</b><span>%s</span></label>%s'
            '<p class="sn-p"><em data-px="%s">%s</em></p></div>') % (k, k, ' checked' if coche else '', titre, ds, extra, k, prix)
def carte_ck(k, titre, ds, prix, img, txt='', coche=None, px_avant='', attr=''):
    # carte de chiffrage : la photo, le nom dans l'encoche du bas, le prix dans celle du haut ; cochée, elle entre dans le devis
    if coche is None:
        tete, fin, tag = '<div class="ck"%s>' % attr, '</div>', ''
    else:
        tete = '<input type="checkbox" class="ck-i" id="sz-%s" data-b="%s"%s><label class="ck" for="sz-%s">' % (k, k, ' checked' if coche else '', k)
        fin, tag = '</label>', '<span class="ck-x" aria-hidden="true"></span>'
    return ('<div class="ck-w">' + tete + '<span class="im"><img src="%s" alt="" loading="lazy"></span>%s'
            '<span class="lab"><b class="d">%s</b><span>%s</span></span><span class="lab-d">%s<em data-px="%s">%s</em></span>' + fin
            + ('<p class="ck-t">%s</p>' % txt if txt else '') + '</div>') % (img, tag, titre, ds, '<small>%s</small>' % px_avant if px_avant else '', k, prix)
saison = ('<div class="cz rv" data-sz><div class="cz-g">'
  '<div class="cz-q" data-evt><p class="d"><label for="sz-n">Événements à annoncer</label></p>' + regle('sz-n', 10, 1, 60, 'Nombre d’événements') + '</div>'
  '<div class="cz-q"><p class="d"><label for="sz-p">Soirées photographiées</label></p>' + regle('sz-p', 0, 0, 24, 'Nombre de soirées photographiées') + '</div>'
  '<div class="cz-tot"><p><small>Votre saison</small><b class="d" data-tot>1&nbsp;490' + E + '</b></p><button type="button" class="bt" data-est data-g="Design graphique">Demander ce devis ' + AR + '</button></div>'
  '</div><div class="cz-c">'
  + carte_ck('bro', 'Brochure de saison', 'Jusqu’à 28 pages.', '1&nbsp;490' + E, '/p/t/atrium-4.webp',
             'Au-delà de 28 pages, 180' + E + ' par cahier de 4 pages. Mise en page complète, vos relectures comprises, fichier aux normes de votre imprimeur et suivi du bon à tirer.', True)
  + carte_ck('dec', 'Déclinaisons', '10 événements compris.', '1&nbsp;490' + E, '/p/t/affiches-15.webp',
             'Votre saison déclinée sur tous vos supports. Pour la saison : affiche, programme de poche, annonce sur vos réseaux, habillage de vos comptes, bannières du site et de la billetterie, gabarits. Pour chaque événement : affiche, publication, story, vignette pour le site, visuel pour écran. <span class="nw">Au-delà</span> de 10&nbsp;événements, 75' + E + ' par événement.', False)
  + carte_ck('ph', 'Photographie de scène', '350' + E + ' la soirée.', '0' + E, '/p/t/danakil-2.webp',
             'Prise de vue, traitement et trajet, droits d’utilisation inclus, sélection livrée sous trois jours.', False)
  + '</div></div>')

REAL_CU = [('La Soute', '/projets/la-soute/', '', '/projets/la-soute/img/carte.webp', 'Salle de spectacle'), ('L’Ellipse', '/projets/ellipse-saison-septembre-decembre-2026/', '', '/projets/ellipse-saison-septembre-decembre-2026/img/affiches.webp', 'Septembre-décembre 2026'), ('L’Ellipse', '/projets/ellipse-saison-2025-2026/', '', '/projets/ellipse-saison-2025-2026/img/s25.webp', 'Saison 2025-2026'), ('L’Ellipse', '/projets/ellipse-saison-2024-2025/', '', '/projets/ellipse-saison-2024-2025/img/s24a.webp', 'Saison 2024-2025'), ('L’Ellipse', '/projets/ellipse-saison-2023-2024/', '', '/projets/ellipse-saison-2023-2024/img/s23.webp', 'Saison 2023-2024'),
           ('MJC La Marelle', '/projets/mjc-la-marelle/', '', '/projets/mjc-la-marelle/img/carte.webp', 'Saison culturelle 26/27'), ('Atrium', '/projets/atrium/', '', '/p/t/atrium-5.webp', 'Saison culturelle 25/26'),
           ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2026/', '', '/projets/festin-d-mouettes-2026/img/abri.webp', 'Édition 2026'), ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2025/', '', '/projets/festin-d-mouettes-2025/img/f25.webp', 'Édition 2025'), ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2024/', '', '/projets/festin-d-mouettes-2024/img/f24.webp', 'Édition 2024'), ('Fest’in d’mouettes', '/projets/festin-d-mouettes-2023/', '', '/projets/festin-d-mouettes-2023/img/f23.webp', 'Édition 2023'), ('Affiches', '/affiches/', 'affiches', '/p/t/affiches-6.webp', 'Sélection')]
real_cu = ''.join(_rc(l, r, im, t, k) for t, l, r, im, k in REAL_CU)
cu_droite = ('<div class="mh-gr" aria-hidden="true"><img class="a" src="/projets/la-soute/img/affiche.webp" alt=""><img class="b" src="/projets/mjc-la-marelle/img/p1.webp" alt="">'
             '<img class="c" src="/p/t/atrium-1.webp" alt=""></div>')
cu_act = '<div class="mh-ac"><a class="bt" href="#saison">Composer ma saison %s</a></div>' % AR
cu = entete('Culture', 'La saison', 'avant la scène.', 'Brochures, affiches, déclinaisons et photographie de scène pour les salles, les festivals et les lieux culturels.',
            ' u-papier mh-gr-s', FG('Saison', 'right:-2vw;font-size:calc(var(--fg-t) * 1.05)'), cu_droite, cu_act)
cu += ('<section class="sec feuille dk u-noir" data-dark id="realisations" aria-labelledby="t-re">' + FG('Saisons', 'right:-2vw;bottom:-.3em;--vy:-80px;font-size:calc(var(--fg-t) * .72)') +
       '<div class="w"><div class="sec-t rv"><div><p class="pt"><i>01</i><span>Réalisations</span></p><h2 class="d" id="t-re">Réalisations<span class="it">Des lieux, des saisons</span></h2></div></div>'
       '<div class="rail rv" id="cu-reals" role="region" aria-label="Réalisations">' + real_cu + '</div></div></section>'
       '<section class="sec feuille ad-f u-papier" aria-labelledby="t-sc"><div class="w"><div class="sec-t rv"><div><p class="pt"><i>02</i><span>Sur scène</span></p>'
       '<h2 class="d" id="t-sc">Sur scène<span class="it">Les soirs de spectacle, photographiés</span></h2></div></div>'
       '<div class="rail rv" id="cu-scene" role="region" aria-label="Sur scène">' + sur_scene + '</div><p class="sc-ac rv"><a class="bt ct" href="/metiers/photographie/">Voir la photographie ' + ar() + '</a></p></div></section>'
       + offre('03', 'saison', 'Saison', 'à partir de 1&nbsp;490' + E, '', saison, 'u-noir', FG('Saison', 'right:-3vw;top:-.38em;--vy:-70px;font-size:calc(var(--fg-t) * .62)'))
       + faq(FQ_CU, fill=('Et pendant la saison ?', 'Rédaction, publications, changements de dernière minute : Fill prend le relais, au mois.'))
       + contact_r('Votre saison, chiffrée sous 48 heures', 'Design graphique') + SCRIPT_OFFRE)
page('metiers/culture', 'Brochures et communication de saison culturelle · Studio ES', 'Brochures de saison, affiches, déclinaisons et photographie de scène pour les salles, festivals et lieux culturels. À partir de 1 490 €.',
     'https://studioes.fr/metiers/culture/', AG(cu), ld=LD2('Culture', 'https://studioes.fr/metiers/culture/', 'Communication de saison culturelle', [('Brochure de saison', 1490), ('Déclinaisons de saison', 1490)], FQ_CU))

# ---------- Photographie ----------
FQ_PH = [
    ('Comment se passe une commande ?', 'Vous nous donnez la date et le lieu : le devis arrive sous 48 heures. La date est réservée à votre accord et au versement d’un acompte de 30&nbsp;%, le solde se règle à la livraison des photos. Pour une structure publique, un bon de commande suffit et la facture est déposée sur Chorus Pro.'),
    ('Combien de photos recevons-nous ?', 'Une sélection resserrée plutôt qu’un nombre : nous gardons les images qui comptent, chacune traitée une à une. Vous n’avez rien à trier.'),
    ('Quand recevons-nous les photos ?', 'Sous trois jours. Une sélection livrée le soir même pour vos réseaux est possible en option, à 150' + E + '.'),
    ('Pouvons-nous utiliser les photos pour toute notre communication ?', 'Oui, les droits d’utilisation sont inclus. Le détail figure dans <a href="/conditions/">nos conditions</a>.'),
    ('Vous déplacez-vous hors de Bretagne ?', 'Oui, partout en France.'),
    ('Faites-vous aussi de la vidéo ?', 'Non. Nous ne faisons que de la photographie, pour la faire bien.'),
]
_RI = {r['id']: r for r in _R}
TETES2 = [('philippe-katerine', 1), ('gael-faye', 0), ('matmatah', 9), ('la-fouine', 0), ('fatal-bazooka', 0), ('helena', 2), ('danakil', 7), ('pub-eucalyptus', 1)]
tetes2 = ''.join('<a class="ta ta%d" href="/%s/" data-r="%s"><img src="/p/%s.jpg" alt="" loading="lazy"><span><b class="d">%s</b><small>%s</small></span></a>' % (
    i + 1, r, r, _RI[r]['ph'][min(j, len(_RI[r]['ph']) - 1)], _RI[r]['t'], _KR.get(_RI[r]['k'], '')) for i, (r, j) in enumerate(TETES2))
ph2_act = '<div class="mh-ac"><a class="bt" href="#formules">Voir les formules %s</a></div>' % AR
ph2_droite = ph_droite.replace('/p/t/voeux-ph-2.webp', '/p/t/pub-petites-folies-2.webp').replace('/projets/fl-auto/img/photo-2.webp', '/p/t/matmatah-10.webp')
def carte_of(titre, ds, px, inc, img, suf='', bouton='Demander mon devis', attr='data-est', pre='', rare=False):
    # formule : image, titre, une ligne, prix, ce qui est compris, bouton ; les mêmes rangées d'une carte à l'autre
    chiffre = px[0].isdigit()
    fm = '%s (%s%s%s%s)' % (titre, 'dès ' if pre else '', px if chiffre else px.lower().replace('&nbsp;', ' '), E.replace('&nbsp;', ' ') if chiffre else '', suf)
    return ('<article class="of ph rv%s" data-fm="%s"><div class="im"><img src="%s" alt="" loading="lazy"></div><div class="lab"><h3 class="d">%s</h3><p class="ds">%s</p>'
            '<p class="px">%s<b class="prix">%s</b>%s</p><ul class="inc">%s</ul>'
            '<div class="pied"><button type="button" class="bt sm" %s>%s %s</button></div></div></article>') % (
        ' rare' if rare else '', fm, img, titre, ds, '<small>%s</small>' % pre if pre else '', px, '<span class="u">€%s</span>' % suf if chiffre else '',
        ''.join('<li><svg class="i"><use href="#ok"/></svg>%s</li>' % x for x in inc), attr, bouton, AR)
cartes_ph = '<div class="grp grp2">%s%s</div><p class="note rv">Sélection livrée sous trois jours.</p>' % (
    carte_of('Soirée', 'Un concert ou une demi-journée sur place.', '350', ['Prise de vue, traitement et trajet', 'Droits d’utilisation inclus', 'Livraison le soir même en option, 150' + E], '/p/t/philippe-katerine-2.webp'),
    carte_of('Journée ou festival', 'Une journée entière, ou chaque jour d’un festival.', '550', ['Prise de vue, traitement et trajet', 'Droits d’utilisation inclus', 'Images du jour pour vos réseaux'], '/p/t/pub-petites-folies-1.webp', ' par jour', rare=True))
ph2 = entete('Photographie', 'La scène', 'sur le vif.', 'Photographie de concerts et de festivals : la scène, le public, les coulisses.',
             ' u-noir mh-ph-s', FG('Photo', 'right:-2vw;font-size:calc(var(--fg-t) * 1.1)'), ph2_droite, ph2_act, True)
ph2 += ('<section class="sec feuille ph-f u-papier" id="reportages" aria-labelledby="t-tr">' + FG('Reportage', 'right:-2vw;bottom:-.3em;--vy:-80px;font-size:calc(var(--fg-t) * .72)') +
        '<div class="w"><div class="sec-t rv"><div><p class="pt"><i>01</i><span>Portfolio</span></p><h2 class="d" id="t-tr">Reportages<span class="it">Concerts et festivals</span></h2></div></div>'
        '' + travaux.replace('<h3 class="d">Reportages récents</h3>', '<h3 class="d">Tous les reportages</h3>').replace('id="travaux"', 'id="photographie"') + '\n</section>'
        + offre('02', 'formules', 'Formules', 'à partir de 350' + E, '', cartes_ph, 'u-noir', '')
        + faq(FQ_PH, fill=('Et le lendemain ?', 'Publier les images, annoncer la suite : Fill s’en charge, au mois.'))
        + contact_r('Votre date, chiffrée sous 48 heures', 'Photographie'))
page('metiers/photographie', 'Photographe de concerts et de festivals · Studio ES', 'Photographie de concerts et de festivals en Bretagne et partout en France : la scène, le public, les coulisses. À partir de 350 €.',
     'https://studioes.fr/metiers/photographie/', AG(ph2), og='og-photo.jpg',
     ld=LD2('Photographie', 'https://studioes.fr/metiers/photographie/', 'Photographie de concerts et de festivals', [('Soirée', 350), ('Journée ou festival, par jour', 550)], FQ_PH))

# ---------- Sites ----------
FQ_SI = [
    ('Comment se passe une commande ?', 'Vous décrivez votre activité : le devis arrive sous 48 heures. Le site démarre à votre accord et au versement d’un acompte de 30&nbsp;%. Vous relisez une première version, deux allers-retours de corrections sont compris, puis le site est mis en ligne avec votre validation. Le solde se règle à la mise en ligne.'),
    ('Que devons-nous fournir ?', 'Votre logo, vos photos et vos textes si vous en avez. S’il manque quelque chose, nous vous aidons à le réunir.'),
    ('À qui appartient le site ?', 'À vous. Le site et son contenu vous sont remis, et vous pouvez partir quand vous voulez.'),
    ('Pourrons-nous le modifier ?', 'Vous nous écrivez, nous le faisons. Pour des mises à jour régulières, Fill s’en charge au mois.'),
    ('Le site sera-t-il visible sur Google ?', 'Oui. Chaque site est construit pour être référencé, et nous le déclarons aux moteurs de recherche à la mise en ligne.'),
    ('Et si nous avons déjà un site ?', 'Nous repartons de ce qui existe : vos contenus, votre adresse, votre référencement. Rien n’est perdu au passage.'),
]
_VIT = VITRINE
VITRINE = [v for v in _VIT if v[0] in ('pierceval', 'soute', 'fill')]
vit_sites = vitrine()
VITRINE = [v for v in _VIT if v[0] in ('flouz', 'plateforme')]
vit_outils = vitrine()
VITRINE = _VIT
apercu = re.search(r'<div class="ae rv" id="apercu".*?<script src="/apercu.js[^>]*></script>\s*</div>', wb, re.S).group(0).replace('de la formule Essentiel', 'de la formule Vitrine').replace('href="#web"', 'href="#offre"')
# refonte du module : le titre en tête de rubrique, les étapes dans la colonne du titre, le formulaire dans une carte sombre (carte sombre sur fond clair)
apercu = apercu.replace('<h3 class="d" id="t-ae">', '<h2 class="d" id="t-ae">').replace('avant même d’en parler.</span></h3>', 'avant même d’en parler.</span></h2>')
_pas = re.search(r'<ol class="ae-pas".*?</ol>', apercu, re.S).group(0)
apercu = apercu.replace(_pas, '').replace('aussi envoyé par e-mail<input', 'aussi envoyé par <span class="nw">e-mail</span><input')
apercu = apercu.replace('</p>\n      </div>\n      <div class="ae-c"', '</p>\n' + re.sub(r'(<li[^>]*>)', r'\1<i></i>', _pas) + '\n      </div>\n      <div class="ae-c"', 1)
cartes_si = '<div class="grp grp2">%s%s</div><p class="note rv">Suivi à 9%s par mois avec chaque site : hébergement et nom de domaine. Un mois de préavis suffit pour l’arrêter. Paiement en plusieurs fois possible.</p>' % (
    carte_of('Vitrine', 'Une page à votre identité. 120' + E + ' par page supplémentaire, jusqu’à quatre pages.', '490', ['Mise en ligne sous dix jours', 'Rédigé et référencé pour vous', 'Lisible sur téléphone comme sur ordinateur'], '/accueil/m_vitrine.webp', '', 'Démarrer mon site', 'data-est data-k="site"'),
    carte_of('Sur mesure', 'Plusieurs pages et des modules : réservation, billetterie, vente et devis en ligne.', '990', ['Chiffré sur devis, sous 48 heures', 'Un module par besoin', 'Les mêmes soins que la formule Vitrine'], '/accueil/m_sites.webp', '', 'Décrire mon projet', 'data-est data-k="site"', 'dès', rare=True), E)
_V = {v[0]: v for v in _VIT}
def _pj(k, ar_, ims):
    v = _V[k]; return (v[1], v[2], v[3], ar_, [(e[0], e[1], im) for e, im in zip(v[5], ims)])
_d = lambda p, L: ['/projets/%s/img/d-%s-800.webp' % (p, x) for x in L]
# réalisations en cartes, comme la culture et la photographie : un aperçu à dominante photo ou maquette par projet
real_si = '<div class="rail rv" role="region" aria-label="Réalisations">' + ''.join(_rc(l, '', im, t, k) for t, l, im, k in [
    ('Pierceval Tattoo', '/projets/pierceval-tattoo/', '/projets/pierceval-tattoo/img/carte.webp', 'Site, réservation et carte cadeau'),
    ('La Soute', '/projets/la-soute/', '/projets/la-soute/img/carte.webp', 'Site et billetterie'),
    ('Fill', '/projets/fill/', '/projets/fill/img/carte.webp', 'Marque, site et simulateur')]) + '</div>'
si_act = '<div class="mh-ac"><a class="bt" href="#offre">Voir les formules %s</a></div>' % AR
si = entete('Sites', 'Un site', 'sans le chantier.', 'Sites vitrines et sites sur mesure pour les commerces, les indépendants et les lieux culturels.',
            ' u-papier mh-wb-s', '', wb_droite, si_act)
si += ('<section class="sec feuille dk u-noir" data-dark id="vitrine" aria-labelledby="t-vi">'
       '<div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-vi">Réalisations<span class="it">Un projet, un usage</span></h2></div></div>' + real_si + '</div></section>'
       '<section class="sec feuille libre ap-f u-papier" aria-label="Votre site en aperçu"><div class="w">' + apercu + '</div></section>'
       + offre('02', 'offre', 'Formules', 'à partir de 490' + E, '', cartes_si, 'u-noir')
       + faq(FQ_SI, fill=('Un site vit.', 'Actualités, nouvelles pages, publications : Fill le tient à jour, au mois.'))
       + contact_r('Votre site, chiffré sous 48 heures', 'Web'))
page('metiers/sites', 'Création de sites internet · Studio ES', 'Sites vitrines et sites sur mesure pour les commerces, les indépendants et les lieux culturels. À partir de 490 €, mis en ligne sous dix jours.',
     'https://studioes.fr/metiers/sites/', AG(si), og='og-web.jpg',
     ld=LD2('Sites', 'https://studioes.fr/metiers/sites/', 'Création de sites internet', [('Site Vitrine', 490), ('Site sur mesure', 990)], FQ_SI))

# ---------- Outils ----------
FQ_OU = [
    ('Combien coûte le suivi ?', '9' + E + ' par mois pour un outil sans compte ni base de données. 19' + E + ' avec des comptes utilisateurs et des données enregistrées. 39' + E + ' avec plusieurs profils aux droits différents, des automatisations ou des envois de <span class="nw">e-mails</span>. Le montant figure sur votre devis.'),
    ('Comment se passe une commande ?', 'Le devis arrive sous 48 heures. L’outil démarre à votre accord et au versement d’un acompte de 30&nbsp;%, ou à réception du bon de commande pour une structure publique. Vous l’essayez avant la livraison, deux allers-retours de corrections sont compris, et le solde se règle à la livraison.'),
    ('Comment savoir quel outil il nous faut ?', 'Décrivez-nous ce qui vous prend du temps. Nous revenons vers vous avec une proposition d’outil et son prix.'),
    ('Faut-il installer quelque chose ?', 'Non. L’outil s’ouvre dans un navigateur, sur ordinateur comme sur téléphone.'),
    ('Où sont nos données ?', 'En France, sur un hébergement ouvert à votre nom. Elles vous appartiennent et vous sont remises sur simple demande.'),
    ('L’outil utilise-t-il l’intelligence artificielle ?', 'Par défaut, non : nous concevons avec l’IA, mais l’outil fonctionne sans elle. Si une fonction en a besoin, nous vous le disons avant et vous décidez.'),
    ('Et si nos besoins changent ?', 'L’outil évolue avec vous. Chaque ajout est chiffré à part, avant d’être fait.'),
]
real_ou = '<div class="rail rv" role="region" aria-label="Réalisations">' + ''.join(_rc(l, '', im, t, k) for t, l, im, k in [
    ('flouz.', '/projets/flouz/', '/projets/flouz/img/carte.webp', 'Application de budget'),
    ('Plateforme interne', '/projets/plateforme-interne/', '/projets/plateforme-interne/img/carte.webp', 'Prospection, clients et encaissements')]) + '</div>'
# l'audit : une troisième carte, en négatif des deux autres
carte_au = ('<article class="of ph au rv rare" data-fm="Audit (dès 450 € par service)"><div class="im"><img src="/p/t/fl-auto-photo-4.webp" alt="" loading="lazy"></div>'
            '<div class="lab"><p class="au-k">Plusieurs services à équiper ?</p><h3 class="d">Audit</h3><p class="ds">Nous observons vos services, puis vous disons par écrit quoi outiller en premier.</p>'
            '<p class="px"><small>dès</small><b class="prix">450</b><span class="u">€ par service</span></p><ul class="inc">%s</ul>'
            '<div class="pied"><a class="bt sm" href="/audit/">Voir l’audit %s</a></div></div></article>') % (
    ''.join('<li><svg class="i"><use href="#ok"/></svg>%s</li>' % x for x in ['Une demi-journée sur place, avec vos équipes', 'Par service : tâches relevées, temps passé, outil proposé et son prix', 'Dès deux services, une synthèse remise à la direction']), AR)
cartes_ou = ('<div class="grp grp3">%s%s%s</div><p class="note rv">Suivi à 9, 19 ou 39%s par mois avec chaque outil, précisé au devis : hébergement et maintenance.</p>') % (
    carte_of('Outil', 'Un outil pour une tâche précise, accessible depuis un navigateur.', '490', ['Sur ordinateur comme sur téléphone', 'Hébergement ouvert à votre nom', 'Pris en main avec vous'], '/accueil/m_outils.webp', '', 'Décrire mon besoin', 'data-est data-k="app"', 'dès'),
    carte_of('Sur mesure', 'Plusieurs fonctions, plusieurs utilisateurs, des droits d’accès.', 'Sur&nbsp;devis', ['Conçu à partir de votre façon de travailler', 'Livré par étapes', 'Documenté, donc reprenable par un autre prestataire'], '/accueil/r_plateforme.webp', '', 'Décrire mon projet', 'data-est data-k="app"'), carte_au, E)
ou_act = '<div class="mh-ac"><a class="bt" href="#offre">Voir les formules %s</a></div>' % AR
ou = entete('Outils', 'Un outil', 'à la place du tableur.', 'Outils de gestion sur mesure pour les entreprises et les collectivités : suivi de clients, de budget, de demandes, de planning.',
            ' u-noir mh-wb-s', '', '', ou_act, True)
ou += ('<section class="sec feuille u-papier" id="realisations" aria-labelledby="t-re">'
       '<div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-re">Réalisations<span class="it">Un outil, une tâche</span></h2></div></div>' + real_ou + '</div></section>'
       + offre('02', 'offre', 'Formules', 'à partir de 490' + E, '', cartes_ou, 'u-noir')
       + faq(FQ_OU) + contact_r('Votre outil, chiffré sous 48 heures', 'Web'))
page('metiers/outils', 'Outils de gestion sur mesure · Studio ES', 'Outils de gestion sur mesure pour les entreprises et les collectivités : suivi de clients, de budget, de demandes, de planning. À partir de 490 €.',
     'https://studioes.fr/metiers/outils/', AG(ou), og='og-web.jpg',
     ld=LD2('Outils', 'https://studioes.fr/metiers/outils/', 'Création d’outils de gestion sur mesure', [('Outil', 490)], FQ_OU))

# ---------- Audit (hors menu, page d'arrivée des messages aux directions générales) ----------
FQ_AU = [
    ('Comment se passe une commande ?', 'Vous indiquez les services concernés : le devis arrive sous 48 heures. Chaque fiche est remise sous cinq jours ouvrés après la demi-journée dans le service, la synthèse sous dix jours ouvrés après le dernier service. Pour une collectivité, un bon de commande suffit pour fixer les dates, et la facture est déposée sur Chorus Pro après la remise des fiches. Pour une entreprise, les dates sont fixées à votre accord et au versement d’un acompte de 30&nbsp;%.'),
    ('Faut-il passer par un marché public ?', 'En dessous de 60&nbsp;000' + E + ' HT, la commande peut se faire sans publicité ni mise en concurrence préalables. Un audit complet reste très en dessous de ce seuil.'),
    ('Où sont hébergées les données ?', 'En France, sur un hébergement ouvert au nom de la collectivité.'),
    ('Qui est responsable des données ?', 'La collectivité reste responsable de traitement. Nous intervenons comme sous-traitant, avec un contrat qui le précise.'),
    ('Les outils utilisent-ils l’intelligence artificielle ?', 'Par défaut, non : nous concevons avec l’IA, mais l’outil fonctionne sans elle. Si une fonction devait y faire passer des données, le service utilisé serait inscrit au contrat et soumis à votre accord.'),
    ('Que se passe-t-il si la collaboration s’arrête ?', 'Le code source et les données vous sont remis, et chaque outil est documenté pour être repris par un autre prestataire.'),
    ('Et notre prestataire informatique ?', 'Nous travaillons avec lui. Il est informé dès l’audit et garde la main sur votre système.'),
]
# Ce que vous recevez : les trois temps, et la fiche de diagnostic montrée telle qu'elle est remise (exemple)
recu = ('<div class="rcv rv"><ol class="rcv-l">%s</ol>'
        '<figure class="fd" aria-label="Exemple de fiche de diagnostic"><figcaption><b class="d">Fiche de diagnostic</b><span>Exemple</span></figcaption>'
        '<p class="fd-s">Service des ressources humaines</p>'
        '<table><thead><tr><th scope="col">Tâches relevées</th><th scope="col">Temps passé</th></tr></thead><tbody>'
        '<tr><td>Suivi des demandes de congés</td><td>6&nbsp;h par mois</td></tr>'
        '<tr><td>Relance des pièces manquantes</td><td>4&nbsp;h par mois</td></tr>'
        '<tr><td>Mise à jour du tableau des effectifs</td><td>3&nbsp;h par mois</td></tr></tbody></table>'
        '<p class="fd-o"><small>Outil proposé</small><span>Suivi des demandes, avec relances</span><b class="d">490' + E + '</b></p></figure></div>') % ''.join(
    '<li><b class="d">%s</b><p>%s</p></li>' % x for x in [
    ('Une demi-journée par service', 'Sur place, avec les agents qui font le travail.'),
    ('Une fiche de diagnostic', 'Par service, sous cinq jours ouvrés : tâches relevées, temps passé, outil proposé et son prix.'),
    ('Une synthèse', 'À partir de deux services, une restitution à la direction sous dix jours ouvrés.')])
audit = ('<div class="cz cz-au rv" data-au><div class="cz-g">'
         '<div class="cz-q"><p class="d"><label for="au-n">Services à auditer</label></p>' + regle('au-n', 1, 1, 30, 'Nombre de services') + '</div>'
         '<div class="cz-tot"><p><small>Votre audit</small><b class="d" data-tot>450' + E + '</b></p><button type="button" class="bt" data-est>Demander ce devis ' + AR + '</button></div>'
         '<p class="cz-n">Les outils retenus sont chiffrés à part, à partir de 490' + E + '.</p>'
         '</div><div class="cz-c">'
         + carte_ck('sv', 'Audit des services', 'Une demi-journée sur place et sa fiche de diagnostic.', '450' + E, '/p/t/fl-auto-photo-4.webp',
                    '450' + E + ' par service : les tâches relevées avec ceux qui les font, le temps passé, l’outil proposé et son prix.')
         + carte_ck('sy', 'Synthèse et restitution', 'À partir de deux services.', '0' + E, '/accueil/m_synthese.webp',
                    'Une restitution à la direction : ce qui revient d’un service à l’autre, et par où commencer.', attr=' data-syn')
         + '</div></div>')
au_act = '<div class="mh-ac"><a class="bt" href="#offre">Chiffrer mon audit %s</a></div>' % AR
au = entete('Audit', 'L’audit', 'avant l’outil.', 'Pour les collectivités et les entreprises : une demi-journée dans chaque service pour relever les tâches répétitives et dire, par écrit, lesquelles un outil peut alléger.',
            ' u-noir mh-wb-s', FG('Audit', 'right:-3vw;font-size:calc(var(--fg-t) * 1.15)'), '', au_act, True)
au += ('<section class="sec feuille u-papier" aria-labelledby="t-rc"><div class="w"><div class="sec-t rv"><div><h2 class="d" id="t-rc">Ce que vous recevez<span class="it">Par écrit, service par service</span></h2></div></div>' + recu + '</div></section>'
       + offre('02', 'offre', 'Audit', 'à partir de 450' + E, '', audit + '<div class="pv pv-n rv"><p class="pv-c d">Dans un service administratif où ce dispositif est en place, les tâches récurrentes prennent jusqu’à quatre fois moins de temps.</p>'
         '<p class="lead">Ce temps ne supprime pas un poste : il revient aux missions que le service repoussait.</p></div>', 'u-noir')
       + faq(FQ_AU) + contact_r('Votre audit, chiffré sous 48 heures') + SCRIPT_OFFRE)
page('audit', 'Audit des tâches répétitives, service par service · Studio ES', 'Une demi-journée dans chaque service pour relever les tâches répétitives et proposer, par écrit, les outils qui les allègent. À partir de 450 €.',
     'https://studioes.fr/audit/', AG(au), ld=LD2('Audit', 'https://studioes.fr/audit/', 'Audit d’organisation et outils de gestion', [('Audit, par service', 450)], FQ_AU))
_f = os.path.join(OUT, 'audit', 'index.html'); _h2 = open(_f, encoding='utf8').read()
open(_f, 'w', encoding='utf8').write(_h2.replace('<meta name="robots" content="%s">' % ROBOTS, '<meta name="robots" content="noindex">', 1))

# ---------- Tarifs ----------
TARIFS = [
    ('Culture', '/metiers/culture/', [('Brochure de saison, jusqu’à 28 pages', '1&nbsp;490' + E), ('Cahier de 4 pages supplémentaire', '180' + E), ('Déclinaisons : supports de la saison et de 10&nbsp;événements', '1&nbsp;490' + E),
                                    ('Événement supplémentaire', '75' + E), ('Pièce à l’unité : dossier de presse, encart, bâche, invitation, carte d’abonné', '35' + E)]),
    ('Photographie', '/metiers/photographie/', [('Soirée ou demi-journée', '350' + E), ('Journée ou festival', '550' + E + ' par jour')]),
    ('Sites', '/metiers/sites/', [('Vitrine', 'À partir de 490' + E), ('Sur mesure', 'Sur devis, à partir de 990' + E), ('Suivi', '9' + E + ' par mois')]),
    ('Outils', '/metiers/outils/', [('Outil', 'À partir de 490' + E), ('Suivi', '9, 19 ou 39' + E + ' par mois')]),
    ('Audit', '/audit/', [('Par service', '450' + E), ('Synthèse et restitution, à partir de deux services', '450' + E)]),
]
tf = entete('Tarifs', 'Les tarifs', '', 'Un prix d’entrée pour chaque service, et le <span class="nw">sur-mesure</span> sur devis.', ' u-noir', FG('Tarifs', 'right:-2vw;bottom:-.42em;font-size:calc(var(--fg-t) * .95)'), '', '', True)
# Tarifs : on touche les lignes dont on a besoin, le devis se compose à côté. (libellé, prix, unité, « à partir de »)
# (identifiant, libellé, prix, unité, « à partir de », quantité possible, ligne exigée, ligne ajoutée d'office)
LIGNES = [
    ('Culture', '/metiers/culture/', [('bro', 'Brochure de saison, jusqu’à 28 pages', 1490, '', 0, 0, '', ''), ('cah', 'Cahier de 4 pages supplémentaire', 180, '', 0, 1, 'bro', ''),
                                    ('dec', 'Déclinaisons : supports de la saison et de 10&nbsp;événements', 1490, '', 0, 0, '', ''), ('evt', 'Événement supplémentaire', 75, '', 0, 1, 'dec', ''),
                                    ('pie', 'Pièce à l’unité : dossier de presse, encart, bâche, invitation, carte d’abonné', 35, '', 0, 1, '', '')]),
    ('Photographie', '/metiers/photographie/', [('soi', 'Soirée ou demi-journée', 350, '', 0, 1, '', ''), ('jou', 'Journée ou festival', 550, 'par jour', 0, 1, '', '')]),
    ('Sites', '/metiers/sites/', [('vit', 'Site vitrine, une page', 490, '', 0, 0, '', 'sui'), ('pag', 'Page supplémentaire, jusqu’à quatre pages', 120, '', 0, 1, 'vit', ''), ('mes', 'Site sur mesure', 990, '', 1, 0, '', 'sui'), ('sui', 'Suivi du site', 9, 'par mois', 0, 0, 'vit|mes', '')]),
    ('Outils', '/metiers/outils/', [('out', 'Outil', 490, '', 1, 1, '', 'suo'), ('suo', 'Suivi de l’outil', 9, 'par mois', 1, 0, 'out', '')]),
    ('Audit', '/audit/', [('aud', 'Audit d’un service', 450, '', 0, 1, '', ''), ('syn', 'Synthèse et restitution, à partir de deux services', 450, '', 0, 0, 'aud', '')]),
]
def _px(n): return ('{:,}'.format(n)).replace(',', '&nbsp;') + E
_TQ_IM = {'Culture': '/accueil/m_culture.webp', 'Photographie': '/accueil/m_photo.webp', 'Sites': '/accueil/m_sites.webp', 'Outils': '/accueil/m_outils.webp', 'Audit': '/p/t/fl-auto-photo-4.webp'}
_TL_IM = {'bro': '/p/t/atrium-4.webp', 'cah': '/p/t/atrium-2.webp', 'dec': '/p/t/affiches-15.webp', 'evt': '/p/t/affiches-12.webp', 'pie': '/p/t/editions-1.webp',
          'soi': '/p/t/danakil-2.webp', 'jou': '/p/t/pub-petites-folies-1.webp', 'vit': '/accueil/m_vitrine.webp', 'pag': '/accueil/m_vitrine.webp', 'mes': '/accueil/m_sites.webp', 'sui': '/accueil/r_soute.webp',
          'out': '/accueil/m_outils.webp', 'suo': '/accueil/r_plateforme.webp', 'aud': '/p/t/fl-auto-photo-4.webp', 'syn': '/accueil/m_synthese.webp'}
def _ligne(k, lab, px, u, d, q, req, add):
    return ('<div class="tl" data-id="%s" data-p="%d" data-m="%d" data-d="%d" data-n="%s"%s%s%s>'
            '<button type="button" class="tl-b" aria-pressed="false"><span class="im" aria-hidden="true"><img src="' + _TL_IM.get(k, '/accueil/m_outils.webp') + '" alt="" loading="lazy"></span>'
            '<span class="tl-k" aria-hidden="true"></span><span class="tl-n lab">%s</span><b class="lab-d">%s%s%s</b></button>%s</div>') % (
        k, px, 1 if u == 'par mois' else 0, d, lab.split(' :')[0].split(',')[0], ' data-req="%s"' % req if req else '', ' data-add="%s"' % add if add else '', (' data-q data-max="3"' if k == 'pag' else ' data-q') if q else '',
        lab, 'dès ' if d else '', _px(px), ' ' + u if u else '',
        '<span class="tl-q" hidden><button type="button" data-d="-1" aria-label="Un de moins">−</button><output>1</output><button type="button" data-d="1" aria-label="Un de plus">+</button></span>' if q else '')
tf += ('<section class="sec feuille u-p2" aria-label="Tarifs"><div class="w tq" data-tq><div class="tq-l">%s</div>'
       '<aside class="tk rv" aria-live="polite"><p class="tk-h d">Votre devis</p><p class="tk-v" data-vide hidden></p><ul class="tk-u" data-liste></ul>'
       '<p class="tk-t"><small data-lib>Total</small><b class="d" data-tot>0' + E + '</b><span data-mois hidden></span></p>'
       '<button type="button" class="bt" data-est>Demander ce devis ' + AR + '</button><p class="tk-n">Identité d’un lieu, site de saison avec billetterie, outil sur mesure : sur devis, sous 48 heures. <a href="/conditions/"><u>Les conditions</u></a>.</p></aside>'
       '<div class="tb" data-barre hidden><p><small data-lib2>Total</small><b class="d" data-tot2>0' + E + '</b><span data-mois2></span></p><button type="button" class="bt" data-est>Demander<span class="tb-l"> ce devis</span> ' + AR + '</button></div></div></section>') % ''.join(
    '<div class="tq-g rv"><a class="rc tq-c" href="%s" aria-hidden="true" tabindex="-1"><span class="im"><img src="%s" alt="" loading="lazy"></span><span class="lab"><b>%s</b></span></a>'
    '<div class="tq-d"><h2 class="d"><a href="%s">%s</a></h2><div class="tq-r">%s</div></div></div>' % (l, _TQ_IM.get(n, '/accueil/m_outils.webp'), n, l, n, ''.join(_ligne(*x) for x in L)) for n, l, L in LIGNES)
tf += SCRIPT_OFFRE
tf += contact_r('Votre projet, chiffré sous 48 heures')
page('tarifs', 'Tarifs · Studio ES', 'Les tarifs de Studio ES : saison culturelle à partir de 1 490 €, photographie à partir de 350 €, sites et outils à partir de 490 €, audit à partir de 450 €.',
     'https://studioes.fr/tarifs/', AG(tf), ld=LD('Tarifs', 'https://studioes.fr/tarifs/', 'Saison culturelle, photographie, sites, outils et audit'))
# résiliation en ligne d'un suivi (article L215-1-1 du code de la consommation) : trois étapes, accusé de réception envoyé par la fonction formulaire
page('resilier', 'Résilier le suivi · Studio ES', 'Résilier en ligne le suivi d’un site ou d’un outil réalisé par Studio ES : un mois de préavis, sans frais.',
     'https://studioes.fr/resilier/', AG(open(os.path.join(D, 'resilier.html'), encoding='utf8').read()) + '<script src="/resilier.js?v=1" defer></script>')
entete = _entete_v1  # build.py s'en sert encore pour les pages qu'il écrit ensuite
REFONTE_PAGES = ('metiers/culture', 'metiers/photographie', 'metiers/sites', 'metiers/outils', 'audit', 'tarifs', 'resilier')
print('refonte :', len(REFONTE_PAGES), 'pages')
