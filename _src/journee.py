"""Page Photographie : l'ouverture « la journée sous le pouce ».
Posé après la fabrication, sans rien changer d'autre : python3 _src/journee.py metiers/photographie/index.html
Sans effet si la page les porte déjà. Styles et gestes : /journee.css et /journee.js."""
import re, sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = '2'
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
def tirage(n, x):
    k, m, f, a = x; w, h = Image.open('%s/metiers/photographie/i/%s.webp' % (R, k)).size
    return ('<li class="%s" style="--r:%sdeg;--x:%s%%;--y:%s%%;aspect-ratio:%d/%d"><img src="/metiers/photographie/i/%s.webp" width="%d" height="%d" alt="%s"%s decoding="async"><span class="fe-l" data-m="%s">%s</span></li>') % (
        'p' if h > w else 'l', ROT[n], DX[n], DY[n], w, h, k, w, h, a, ' fetchpriority="high"' if n == 0 else '', m, f)
OUV = ('<section class="fe-h feuille" id="jour" aria-labelledby="h1"><span class="fe-soir" aria-hidden="true"></span><div class="fe-w">'
       '<div class="fe-t"><p class="fil"><a href="/">Studio ES</a><span>/</span><span>Photographie</span></p><h1 class="d" id="h1">La scène<span class="it">sur le vif</span></h1>'
       '<p class="fe-p">Photographie de concerts et de festivals&nbsp;: la&nbsp;scène, le&nbsp;public, les&nbsp;coulisses. <b>À partir de 350&nbsp;€.</b></p><a class="bt fe-gd" href="#formules">Voir les formules <span class="ar">' + FL + '</span></a></div>'
       '<ol class="fe-pile" id="pile">' + ''.join(tirage(n, x) for n, x in enumerate(PILE)) + '</ol>'
       '<div class="fe-c"><p class="fe-m" id="moment" aria-live="polite">' + PILE[0][1] + '</p><div class="fe-r"><span class="fe-tr" aria-hidden="true">' + '<i></i>' * len(PILE) + '</span>'
       '<input type="range" id="heure" min="0" max="%d" step="1" value="0" aria-label="Moment de la journée" aria-valuetext="%s"></div>' % (len(PILE) - 1, PILE[0][1]) +
       '<div class="fe-b"><p class="fe-a" id="aide">Faites passer la journée</p><a class="fe-pt" href="#formules">Voir les formules ' + FL + '</a></div></div></div></section>')
def poser(f):
    h = open(f, encoding='utf8').read()
    if 'id="jour"' in h: return False
    h, a = re.subn(r'<section class="mh rh .*?</section>', lambda m: OUV, h, count=1, flags=re.S)
    assert a, 'page Photographie : repères introuvables'
    h = h.replace('</head>', '<link rel="stylesheet" href="/journee.css?v=%s"></head>' % V, 1).replace('</body>', '<script src="/journee.js?v=%s" defer></script>\n</body>' % V, 1)
    open(f, 'w', encoding='utf8').write(h); return True
if __name__ == '__main__':
    for f in sys.argv[1:]: print(f, 'posé' if poser(f) else 'déjà en place')
