"""Page Photographie : l'ouverture « triptyque » (Gaël Faye, trois instants sur toute la largeur de la feuille). Remplace journee.py.
Posé après la fabrication : python3 _src/ouverture.py metiers/photographie/index.html
Styles et gestes : /ouverture.css et /ouverture.js. Photo : metiers/photographie/i/triptyque.webp (panorama V12 « braise », 2880 x 1200) ;
triptyque-m.webp : distance à la silhouette, pour que seule la fumée bouge."""
import re, sys
V = '1'
FL = '<svg class="i" aria-hidden="true"><use href="#ar"/></svg>'
OUV = ('<section class="ov feuille" data-dark id="ouv" aria-labelledby="h1">'
       '<div class="ov-ph" data-m="/metiers/photographie/i/triptyque-m.webp"><img src="/metiers/photographie/i/triptyque.webp" width="2880" height="1200" alt="Gaël Faye en ombre chinoise sur scène, trois instants d’un même geste dans la fumée orangée" fetchpriority="high" decoding="async"></div>'
       '<div style="position:relative;grid-area:1/1;align-self:end;height:0"><a class="ov-n" href="/gael-faye/">Gaël Faye ' + FL + '</a></div>'
       '<div class="ov-t"><h1 class="d" id="h1">La scène<span class="it">sur le vif</span></h1>'
       '<div class="ov-d"><p>Photographe de concerts et de festivals en&nbsp;Bretagne&nbsp;: la&nbsp;scène, le&nbsp;public, les&nbsp;coulisses.</p>'
       '<a class="ov-px" href="#formules">À partir de 350&nbsp;€ ' + FL + '</a></div></div></section>')
def poser(f):
    h = open(f, encoding='utf8').read()
    h, a = re.subn(r'<section class="(?:mh rh |fe-h |jo |ov ).*?</section>', lambda m: OUV, h, count=1, flags=re.S)
    assert a, 'page Photographie : repères introuvables'
    h = re.sub(r'<link rel="stylesheet" href="/(?:journee|ouverture)\.css[^>]*>|<script src="/(?:journee|ouverture)\.js[^>]*></script>\n?', '', h)
    h = h.replace('</head>', '<link rel="stylesheet" href="/ouverture.css?v=%s"></head>' % V, 1).replace('</body>', '<script src="/ouverture.js?v=%s" defer></script>\n</body>' % V, 1)
    open(f, 'w', encoding='utf8').write(h)
if __name__ == '__main__':
    for f in sys.argv[1:]: poser(f); print(f, 'posé')
