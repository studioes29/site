"""Toutes les icônes (onglet, écran d'accueil, Android), tirées des tracés exacts des logos.
Usage : python3 _src/outils/icones.py <dépôt site> <dépôt fill>
Après un changement, augmenter ?v= sur les liens d'icônes des deux sites."""
import io, sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
S, F = sys.argv[1] + '/', sys.argv[2] + '/'
NOIR, BEIGE = '#141414', '#F7F4EC'
MONO = '179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92 179.42 76.92'
# le contour fait 2,2 dans le logo ; dans un onglet il disparaîtrait, il est donc un peu renforcé sous 64 px
def studio(k):
    """k : hauteur du logo (contour compris) rapportée au carré de 200"""
    e = 200 * k / 182.2
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><style>.c{stroke-width:2.2}@media(max-width:64px){.c{stroke-width:4.6}}</style><rect width="200" height="200" fill="%s"/>'
            '<g transform="translate(100 100) scale(%.4f) translate(-150 -150)"><rect class="c" x="103.67" y="60" width="92.65" height="179.98" fill="none" stroke="%s"/><polygon fill="%s" points="%s"/></g></svg>') % (NOIR, e, BEIGE, BEIGE, MONO)
L1 = 'M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600'
L2 = 'M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C990 662 1030 640 1052 600'
def fill(k, bb, r=0):
    x, y, w, h = bb; e = 64 * k / (h + 96)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="%d" fill="#1A1A1A"/><g transform="translate(32 32) scale(%.5f) translate(%.2f %.2f)" fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round">'
            '<path stroke="#B8A4FF" d="%s"/><path stroke="#FF8A6B" d="%s"/></g></svg>') % (r, e, -(x + w / 2), -(y + h / 2), L1, L2)
def petit(n, m):
    """Studio ES en 16, 32 et 48 px : posé sur la grille de pixels, m px par barre, pour rester net"""
    im = Image.new('RGBA', (n, n), NOIR); d = ImageDraw.Draw(im); l = round(3.617 * m); x, y = (n - l) // 2, (n - 9 * m) // 2
    b = tuple(int(BEIGE[i:i + 2], 16) for i in (1, 3, 5)); f = tuple(round(20 + (c - 20) * .62) for c in b)
    d.rectangle((x - m - 1, y - m - 1, x + l + m, y + 9 * m + m), outline=f + (255,))
    for r in range(9):
        a = (x, x + l) if r % 2 == 0 else ((x, x + m) if r == 5 else (x + l - m, x + l))
        d.rectangle((a[0], y + r * m, a[1] - 1, y + r * m + m - 1), fill=b + (255,))
    return im
def ico(f, ims): ims[-1].save(f, format='ICO', sizes=[i.size for i in ims], append_images=ims[:-1])
with sync_playwright() as p:
    b = p.chromium.launch(); y = b.new_page()
    y.set_content('<svg><path id="a" d="%s"/></svg>' % (L1 + L2)); bb = y.evaluate('(()=>{const r=document.getElementById("a").getBBox();return [r.x,r.y,r.width,r.height]})()')
    def png(svg, n, f=None, alpha=False):
        y.set_viewport_size({'width': n, 'height': n}); y.set_content('<style>*{margin:0}svg{display:block;width:%dpx;height:%dpx}</style>%s' % (n, n, svg))
        im = Image.open(io.BytesIO(y.screenshot(omit_background=True))).convert('RGBA' if alpha else 'RGB')
        if f: im.save(f, optimize=True)
        return im
    open(S + 'favicon.svg', 'w').write(studio(.76))
    for n in (192, 512): png(studio(.70), n, S + 'icon-%d.png' % n)
    png(studio(.56), 512, S + 'icon-maskable-512.png'); png(studio(.68), 180, S + 'apple-touch-icon.png')
    ico(S + 'favicon.ico', [petit(16, 1), petit(32, 2), petit(48, 3)])
    v = fill(.74, bb, 15)
    for d in ('assets/', 'espace/'):
        open(F + d + 'favicon.svg', 'w').write(v)
        for n in (192, 512): png(v, n, F + d + 'icon-%d.png' % n, True)
        png(fill(.56, bb), 512, F + d + 'icon-512-maskable.png')
    for n in (48, 96): png(v, n, F + 'assets/icon-%d.png' % n, True)
    for d in ('', 'espace/'): png(fill(.68, bb), 180, F + d + 'apple-touch-icon.png')
    ico(F + 'favicon.ico', [png(v, n, None, True) for n in (16, 32, 48)]); b.close()
