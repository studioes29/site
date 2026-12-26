"""Page Photographie : l'ouverture « la journée en grand » (une photo par moment, la feuille passe au noir à la nuit).
Posé après la fabrication, sans rien changer d'autre : python3 _src/journee.py metiers/photographie/index.html
Sans effet si la page la porte déjà. Styles et gestes : /journee.css et /journee.js. Photos : metiers/photographie/i/1.webp à 8.webp,
reprises de p/<nom>.jpg (nom en première colonne ci-dessous)."""
import re, sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = '3'
FL = '<svg class="i" aria-hidden="true"><use href="#ar"/></svg>'
# photo d'origine, moment, lieu ou artiste, description, cadrage
M = [("pub-festidreuz-4", "Les portes", "Festidreuz", "Les premiers festivaliers entrent sur le site", "50% 60%"),
     ("pub-festidreuz-10", "Le premier rang", "Festidreuz", "Deux amies rient, accoudées à la barrière", "50% 70%"),
     ("pub-eucalyptus-14", "Au maquillage", "Le Chant de l’Eucalyptus", "Un festivalier se fait maquiller", "34% 50%"),
     ("pub-petites-folies-17", "Entre deux concerts", "Les Petites Folies", "Un couple se prend en photo devant le chapiteau rouge", "50% 70%"),
     ("pub-petites-folies-18", "Le soleil baisse", "Les Petites Folies", "Deux amies se tiennent la main dans la lumière du soir", "50% 40%"),
     ("pub-festidreuz-7", "La nuit tombe", "Festidreuz", "Le premier rang, téléphones levés", "50% 70%"),
     ("danakil-4", "Sur scène", "Danakil", "Le chanteur saute dans les faisceaux des projecteurs", "50% 55%"),
     ("philippe-katerine-11", "La dernière note", "Philippe Katerine", "L’artiste salue, de dos, bras ouverts", "50% 50%")]
def photo(n, x):
    k, m, f, a, p = x; w, h = Image.open('%s/metiers/photographie/i/%d.webp' % (R, n + 1)).size
    return '<li data-f="%s"%s><img src="/metiers/photographie/i/%d.webp" width="%d" height="%d" alt="%s" style="object-position:%s"%s decoding="async"></li>' % (
        f, ' class="on"' if n == 0 else '', n + 1, w, h, a, p, ' fetchpriority="high"' if n == 0 else '')
def moment(n, x):
    return '<li><button type="button" data-n="%d"%s><i aria-hidden="true"></i><span>%s</span></button></li>' % (n, ' aria-current="true"' if n == 0 else '', x[1])
OUV = ('<section class="jo feuille" id="jour" aria-labelledby="h1"><span class="jo-nuit" aria-hidden="true"></span>'
       '<div class="jo-t"><h1 class="d" id="h1">La scène<span class="it">sur le vif</span></h1><p>Photographe de concerts et de festivals en&nbsp;Bretagne&nbsp;: la&nbsp;scène, le&nbsp;public, les&nbsp;coulisses.</p>'
       '<a class="jo-px" href="#formules">À partir de 350&nbsp;€ ' + FL + '</a></div>'
       '<ol class="jo-ph" id="photos">' + ''.join(photo(n, x) for n, x in enumerate(M)) + '</ol>'
       '<div class="jo-n"><p aria-live="polite"><b id="mom">' + M[0][1] + '</b><span id="lieu">' + M[0][2] + '</span></p>'
       '<button type="button" id="pause" aria-label="Mettre en pause"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="p" d="M9 7v10M15 7v10"/><path class="l" d="M9 6.5v11l9-5.5z"/></svg></button></div>'
       '<ol class="jo-j" id="moments" aria-label="Les moments de la journée">' + ''.join(moment(n, x) for n, x in enumerate(M)) + '</ol></section>')
def poser(f):
    h = open(f, encoding='utf8').read()
    if 'class="jo feuille" id="jour"' in h: return False
    h, a = re.subn(r'<section class="(?:mh rh |fe-h ).*?</section>', lambda m: OUV, h, count=1, flags=re.S)
    assert a, 'page Photographie : repères introuvables'
    h = re.sub(r'<link rel="stylesheet" href="/journee\.css[^>]*>|<script src="/journee\.js[^>]*></script>\n?', '', h)
    h = h.replace('</head>', '<link rel="stylesheet" href="/journee.css?v=%s"></head>' % V, 1).replace('</body>', '<script src="/journee.js?v=%s" defer></script>\n</body>' % V, 1)
    open(f, 'w', encoding='utf8').write(h); return True
if __name__ == '__main__':
    for f in sys.argv[1:]: print(f, 'posé' if poser(f) else 'déjà en place')
