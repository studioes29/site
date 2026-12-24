"""Page Photographie : l'ouverture « la journée sous le pouce » et la planche de livraison.
Posé après la fabrication, sans rien changer d'autre : python3 _src/journee.py metiers/photographie/index.html
Sans effet si la page les porte déjà. Styles et gestes : /journee.css et /journee.js."""
import re, sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = '1'
FL = '<svg class="i" aria-hidden="true"><use href="#ar"/></svg>'
PILE = [('fd2', 'Les portes', 'Festidreuz', 'L’entrée du site à l’ouverture, les premiers festivaliers passent sous le portique'),
        ('e10', 'L’après-midi', 'Le Chant de l’Eucalyptus', 'Une festivalière sourit au milieu de la foule'),
        ('e12', 'Derrière le comptoir', 'Le Chant de l’Eucalyptus', 'Des bénévoles préparent les crêpes sous la tente'),
        ('fd10', 'Contre la barrière', 'Festidreuz', 'Deux amies rient, accoudées à la barrière du premier rang'),
        ('pf17', 'Entre deux concerts', 'Les Petites Folies', 'Un couple se prend en photo devant le chapiteau rouge'),
        ('pf8', 'Le soleil baisse', 'Les Petites Folies', 'La foule, bras levés, dans la lumière du soir'),
        ('bk2', 'La nuit', 'Bakermat', 'Un saxophoniste à contre-jour sur scène'),
        ('da8', 'Sous les projecteurs', 'Dali', 'Le chanteur, bras levés, sous les projecteurs'),
        ('pk11', 'La dernière note', 'Philippe Katerine', 'L’artiste salue, de dos, bras ouverts')]
ROT, DX, DY = (-2.4, 1.8, -1.2, 3, -2.6, 1.4, -1.8, 2.6, -1), (-1, 2, -2, 3, -4, 1, -2, 2, 0), (0, -1, 2, -1, 1, 0, 1, -2, 0)
PLANCHE = ['danakil-%d' % i for i in range(1, 9)] + ['philippe-katerine-%d' % i for i in (1, 3, 4, 5, 6, 7, 10)] + ['matmatah-%d' % i for i in (1, 2, 3, 4, 5, 6, 7, 8, 10)]
CHOIX = {'danakil-2', 'danakil-4', 'philippe-katerine-1', 'philippe-katerine-7', 'matmatah-8', 'matmatah-10'}
NOM = {'d': 'Danakil', 'p': 'Philippe Katerine', 'm': 'Matmatah'}
def tirage(n, x):
    k, m, f, a = x; w, h = Image.open('%s/metiers/photographie/i/%s.webp' % (R, k)).size
    return ('<li class="%s" style="--r:%sdeg;--x:%s%%;--y:%s%%;aspect-ratio:%d/%d"><img src="/metiers/photographie/i/%s.webp" width="%d" height="%d" alt="%s"%s decoding="async"><span class="fe-l" data-m="%s">%s</span></li>') % (
        'p' if h > w else 'l', ROT[n], DX[n], DY[n], w, h, k, w, h, a, ' fetchpriority="high"' if n == 0 else '', m, f)
def vignette(i, s):
    w, h = Image.open('%s/p/t/%s.webp' % (R, s)).size; ok = s in CHOIX
    return '<li%s style="--i:%d"><img src="/p/t/%s.webp" width="%d" height="%d" loading="lazy" decoding="async" alt="%s en concert">%s</li>' % (' class="ok"' if ok else '', i, s, w, h, NOM[s[0]],
        '<svg viewBox="0 0 100 120" aria-hidden="true"><path pathLength="1" d="M62 7C28 2 6 26 7 60c1 36 22 55 47 53 27-2 41-27 39-58C91 25 72 8 44 11"/></svg>' if ok else '')
OUV = ('<section class="fe-h feuille" id="jour" aria-labelledby="h1"><span class="fe-soir" aria-hidden="true"></span><div class="fe-w">'
       '<div class="fe-t"><p class="fil"><a href="/">Studio ES</a><span>/</span><span>Photographie</span></p><h1 class="d" id="h1">La scène<span class="it">sur le vif</span></h1>'
       '<p class="fe-p">Photographie de concerts et de festivals&nbsp;: la&nbsp;scène, le&nbsp;public, les&nbsp;coulisses. <b>À partir de 350&nbsp;€.</b></p><a class="bt fe-gd" href="#formules">Voir les formules <span class="ar">' + FL + '</span></a></div>'
       '<ol class="fe-pile" id="pile">' + ''.join(tirage(n, x) for n, x in enumerate(PILE)) + '</ol>'
       '<div class="fe-c"><p class="fe-m" id="moment" aria-live="polite">' + PILE[0][1] + '</p><div class="fe-r"><span class="fe-tr" aria-hidden="true">' + '<i></i>' * len(PILE) + '</span>'
       '<input type="range" id="heure" min="0" max="%d" step="1" value="0" aria-label="Moment de la journée" aria-valuetext="%s"></div>' % (len(PILE) - 1, PILE[0][1]) +
       '<div class="fe-b"><p class="fe-a" id="aide">Faites passer la journée</p><a class="fe-pt" href="#formules">Voir les formules ' + FL + '</a></div></div></div></section>')
LIV = ('<div class="fe-v" id="livraison" data-v="soir"><div class="fe-vt"><h3 class="d">Vos photos<span class="it">en deux temps</span></h3>'
       '<div class="fe-s" role="group" aria-label="Moment de la livraison"><button type="button" data-v="soir" aria-pressed="true">Le soir même</button><button type="button" data-v="tout" aria-pressed="false">Sous trois jours</button><span aria-hidden="true"></span></div>'
       '<div class="fe-tx" aria-live="polite"><p data-p="soir"><b>Une sélection prête à publier.</b> Elle arrive pendant que la salle se vide. Comprise à la journée et en festival, 150&nbsp;€ en plus pour une soirée.</p>'
       '<p data-p="tout" hidden><b>La galerie complète.</b> Chaque image est traitée une à une, droits d’utilisation compris. Vous n’avez rien à trier.</p></div></div>'
       '<ul class="fe-pl">' + ''.join(vignette(i, s) for i, s in enumerate(PLANCHE)) + '</ul></div>')
def poser(f):
    h = open(f, encoding='utf8').read()
    if 'id="jour"' in h: return False
    h, a = re.subn(r'<section class="mh rh .*?</section>', lambda m: OUV, h, count=1, flags=re.S)
    h, b = re.subn(r'<p class="note rv">Sélection livrée sous trois jours\.</p></div></section>', lambda m: '</div><div class="fe-w">' + LIV + '</div></section>', h, count=1)
    assert a and b, 'page Photographie : repères introuvables'
    h = h.replace('</head>', '<link rel="stylesheet" href="/journee.css?v=%s"></head>' % V, 1).replace('</body>', '<script src="/journee.js?v=%s" defer></script>\n</body>' % V, 1)
    open(f, 'w', encoding='utf8').write(h); return True
if __name__ == '__main__':
    for f in sys.argv[1:]: print(f, 'posé' if poser(f) else 'déjà en place')
