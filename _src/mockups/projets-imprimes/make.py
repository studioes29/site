"""Fabrique d'une étude de cas « saison » ou « campagne » sur le modèle validé de l'Ellipse 2025-2026.
Usage : python3 make.py <config.json> [etapes]   étapes : assets flip mur stills page (toutes par défaut)
"""
import json, os, re, sys, subprocess, shutil, glob
from PIL import Image
sys.path.insert(0, '/tmp/e25')
from lib import *   # fond, ombre, place, papier, scale, ld (lit dans F), save

cfg = json.load(open(sys.argv[1]))
ET = sys.argv[2].split(',') if len(sys.argv) > 2 else ['assets', 'flip', 'mur', 'stills', 'page']
SL = cfg['slug']; B = '/tmp/proj/' + SL; A = B + '/a'; os.makedirs(A, exist_ok=True)
SITE = '/home/claude/site'; OUT = SITE + '/projets/' + SL

def boxes(pdf):
    t = subprocess.run(['pdfinfo', '-box', pdf], capture_output=True, text=True).stdout
    m = [float(x) for x in re.search(r'MediaBox:\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)', t).groups()]
    tr = [float(x) for x in re.search(r'TrimBox:\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)', t).groups()]
    n = int(re.search(r'Pages:\s+(\d+)', t).group(1))
    return m, tr, n

def pdfpage(pdf, page, out, width):
    m, tr, n = boxes(pdf)
    tw = tr[2] - tr[0]; dpi = max(20, width / tw * 72 * 1.08)
    tmp = out + '.tmp'
    subprocess.run(['pdftoppm', '-r', '%.1f' % dpi, '-jpeg', '-jpegopt', 'quality=92', '-f', str(page), '-l', str(page), '-singlefile', pdf, tmp], check=True)
    im = Image.open(tmp + '.jpg').convert('RGB'); s = dpi / 72
    im = im.crop((round(tr[0] * s), round((m[3] - tr[3]) * s), round(tr[2] * s), round((m[3] - tr[1]) * s)))
    h = round(im.height * width / im.width); im = im.resize((width, h), Image.LANCZOS); im.save(out, quality=90)
    os.remove(tmp + '.jpg'); return im.size

def imgfile(src, out, maxw):
    im = Image.open(src).convert('RGB'); im.thumbnail((maxw, maxw * 2)); im.save(out, quality=90); return im.size

# ---------- 1. les fichiers de travail ----------
if 'assets' in ET:
    if cfg.get('brochure'):
        pdf = cfg['brochure']; _, _, n = boxes(pdf)
        for p in range(1, n + 1): pdfpage(pdf, p, A + '/p%02d.jpg' % p, 1400)
    for k, f in enumerate(cfg.get('affiches', [])):
        (pdfpage(f, 1, A + '/aff%02d.jpg' % k, 900) if f.endswith('.pdf') else imgfile(f, A + '/aff%02d.jpg' % k, 900))
    for k, f in enumerate(cfg.get('posts', [])): imgfile(f, A + '/post%02d.jpg' % k, 1000)
    for k, f in enumerate(cfg.get('stories', [])): imgfile(f, A + '/story%02d.jpg' % k, 720)
    for k, f in enumerate(cfg.get('autres', [])):
        (pdfpage(f[0], f[1], A + '/aut%02d.jpg' % k, 1000) if f[0].endswith('.pdf') else imgfile(f[0], A + '/aut%02d.jpg' % k, 1000))
    print('fichiers', len(os.listdir(A)))

def liste(prefix): return sorted(os.path.basename(f) for f in glob.glob(A + '/' + prefix + '*.jpg'))
def ratio(f): im = Image.open(A + '/' + f); return im.height / im.width

def film(page, out, n, fps=30):
    if os.environ.get("SEC"): return
    fr = B + '/fr_' + os.path.basename(out).split('.')[0]; shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
    subprocess.run(['python3', '/tmp/e25/rec2x.py', page, fr, str(n)], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(fps), '-i', fr + '/%04d.png', '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    Image.open(fr + '/0040.png').convert('RGB').resize((1600, 1000), Image.LANCZOS).save(out.replace('.mp4', '.webp'), quality=84)
    shutil.rmtree(fr)

os.makedirs(OUT + '/mo', exist_ok=True); os.makedirs(OUT + '/img', exist_ok=True)
# ---------- 2. la brochure qui se feuillette ----------
if 'flip' in ET and cfg.get('brochure'):
    pages = liste('p[0-9]'); n = len(pages); NL = n // 2; r = ratio(pages[0]); H = round(350 * r)
    t = open('/tmp/proj/flip_tpl.html').read()
    t = t.replace('NL=22', 'NL=%d' % NL).replace('height:500px', 'height:%dpx' % H).replace('350px 500px', '350px %dpx' % H)
    t = t.replace('#C6D7E3', cfg.get('fond_film', '#C6D7E3'))
    t = t.replace('top:150px', 'top:%dpx' % (150 + (500 - H) // 2))
    open(A + '/flip.html', 'w').write(t)
    d = 0.7 + (NL - 1) * .42 + 1.3 + .9
    film(A + '/flip.html', OUT + '/mo/brochure.mp4', int(d * 30) + 1)
    print('brochure', NL, 'feuillets')

# ---------- 3. les murs de déclinaisons ----------
if 'mur' in ET:
    sc = []; RAT = {}
    for f in liste('aut'): RAT[f] = round(ratio(f), 3)
    groups = cfg['murs']   # [{type:'post'|'story'|'aff'|'aut', bg, ang, dir}]
    for g in groups:
        L = liste(g['type']) if g['type'] != 'mix' else [f for f in liste('post') + liste('story') + liste('aff') + liste('aut') if f not in g.get('sans', [])]
        if g['type'] == 'mix':
            for f in L: RAT[f] = round(ratio(f), 3)
        if not L: continue
        r = ratio(L[0])
        base = dict(bg=g['bg'], ang=g['ang'], dir=g.get('dir', 'col'), gap=22, r=g.get('r', 18), zoom=g.get('zoom', [1.1, 1.0]))
        if g['type'] == 'story': base.update(w=205, ratio=round(r, 3), v=90, n=8)
        elif g['type'] == 'post' and r < .8: base.update(dir='row', w=420, ratio=round(r, 3), v=80, n=7, r=12)
        elif g['type'] == 'post': base.update(w=250, ratio=round(r, 3), v=70, n=7)
        elif g['type'] == 'aff': base.update(dir='row', w=250, ratio=round(r, 3), v=80, n=5, r=6)
        else: base.update(dir='row', w=300, ratio=0, v=60, n=5, r=8, mix=True)
        base['list'] = L; base['off'] = [((k * 37) % 100) / 100 for k in range(base['n'])]
        sc.append(base)
    js = 'const SC=' + json.dumps(sc) + ';\nSC.forEach(s=>{const L=s.list;s.img=i=>L[(i+Math.floor(i/8)*3)%L.length]});\n'
    js += 'const DS=SC.map(()=>3.2); const D=DS.reduce((a,b)=>a+b,0); window.DUREE=D;\nconst RAT=' + json.dumps(RAT) + ';\n'
    t = open('/tmp/proj/mur_tpl.html').read()
    i0 = t.index("const P=i=>"); i1 = t.index("const root=")
    t = t[:i0] + js + t[i1:]
    # cartes de hauteur libre dans les murs mélangés : ratio lu dans RAT (hauteur / largeur)
    t = t.replace("if(s.mix){h=250;w=h/(RAT[src]||1.42);if(src.startsWith('mp')||src.startsWith('kak')){h=250;w=h/(src.startsWith('mp')?4.2:2.06)}}", "if(s.mix){h=250;w=h/(RAT[src]||.7);}")
    open(A + '/mur.html', 'w').write(t)
    film(A + '/mur.html', OUT + '/mo/declinaisons.mp4', int(3.2 * len(sc) * 30))
    print('murs', len(sc))

# ---------- 4. les images fixes ----------
if 'stills' in ET:
    import lib; lib.F = A + '/'
    W, H = 2800, 1960; bgc = cfg.get('fond', '#C9D9E4')
    def spread(l, r, pw):
        L = scale(ld(l), pw); R = scale(ld(r), pw); h = L.shape[0]; x = np.linspace(0, 1, pw)
        gl = 1 - 0.30 * np.exp(-((1 - x) / 0.035) ** 2) - 0.07 * np.exp(-((1 - x) / 0.2) ** 2)
        gr = 1 - 0.22 * np.exp(-(x / 0.03) ** 2) - 0.05 * np.exp(-(x / 0.16) ** 2)
        return np.hstack([L * gl[None, :, None], R * gr[None, :, None]]) * papier(h, 2 * pw, (0.98, 1.0))[..., None]
    def vign(bg): y, x = np.mgrid[0:H, 0:W]; return bg * (1 - 0.18 * (((x - W * .4) / W) ** 2 + ((y - H * .35) / H) ** 2) * 2)[..., None]
    # en-tête : couverture et, à côté, deux supports en éventail
    bg = fond(W, H, bgc, lumiere=(.1, .0), force=.24, seed=13)
    cote = cfg.get('hero_cote', [])
    for k, f in enumerate(cote):
        m = scale(ld(f), 540); m = m * papier(m.shape[0], m.shape[1], (1, .94))[..., None]
        x, ang = 1620 + k * 520, [-5, 6, 11][k % 3]
        _, a = place(bg.copy(), m, x, 440 + k * 70, ang=ang); bg = ombre(bg, a, 46, 40, 36, fort=.30, contact=.3); bg, _ = place(bg, m, x, 440 + k * 70, ang=ang)
    c = scale(ld(cfg['couverture']), 1000 if ratio(cfg['couverture']) > 1 else 1300); c = c * papier(c.shape[0], c.shape[1], (1.0, .92))[..., None]
    x0 = 330 if cote else (W - c.shape[1]) // 2; y0 = max(80, (H - c.shape[0]) // 2 - 40)
    _, a = place(bg.copy(), c, x0, y0, ang=-4); bg = ombre(bg, a, 66, 58, 56, fort=.34, contact=.34); bg, _ = place(bg, c, x0, y0, ang=-4)
    save(vign(bg), 'cover'); shutil.move('/tmp/e25/o/cover.png', B + '/cover.png')
    # doubles pages
    for k, (l, r) in enumerate(cfg.get('doubles', [])):
        bg = fond(W, H, bgc, lumiere=(.1, .0), force=.24, seed=11 + k)
        b = spread(l, r, 1000 if ratio(l) < 1.5 else 880); x0 = (W - b.shape[1]) // 2; y0 = (H - b.shape[0]) // 2 - 30
        _, a = place(bg.copy(), b, x0, y0, ang=-2.5); bg = ombre(bg, a, 64, 58, 56, fort=.34, contact=.32); bg, _ = place(bg, b, x0, y0, ang=-2.5)
        save(vign(bg), 'double%d' % k); shutil.move('/tmp/e25/o/double%d.png' % k, B + '/double%d.png' % k)
    # planche d'affiches 3 × 2 sur un mur clair
    AF = liste('aff')[:6]
    if len(AF) >= 3:
        bg = fond(W, H, '#E4DDD1', lumiere=(-.1, .3), force=.30, grain=.022, seed=21)
        rows = 2 if len(AF) >= 6 else 1; cols = 3 if rows == 2 else len(AF)
        pw = 560 if rows == 2 else 640; ph = int(pw * ratio(AF[0])); gap = 70
        x0 = (W - (cols * pw + (cols - 1) * gap)) // 2; y0 = (H - (rows * ph + (rows - 1) * gap)) // 2
        for k, f in enumerate(AF[:rows * cols]):
            im = scale(ld(f), pw)[:ph]; im = im * papier(im.shape[0], im.shape[1], (1.0, .95))[..., None]
            x = x0 + (k % cols) * (pw + gap); y = y0 + (k // cols) * (ph + gap)
            _, a = place(bg.copy(), im, x, y); bg = ombre(bg, a, 30, 16, 18, fort=.32, contact=.25, cflou=2); bg, _ = place(bg, im, x, y)
        save(bg, 'affiches'); shutil.move('/tmp/e25/o/affiches.png', B + '/affiches.png')
    for src, n in cfg.get('importer', []):
        im = Image.open(src).convert('RGB'); im.thumbnail((1400, 1400)); im.save(OUT + '/img/%s.webp' % n, quality=86)
        im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(OUT + '/img/%s-800.webp' % n, quality=84)
    for src in cfg.get('copier', []):
        n = os.path.basename(src)
        for suf in ['', '-800']:
            if os.path.exists(SITE + '/projets/' + src + suf + '.webp'): shutil.copy(SITE + '/projets/' + src + suf + '.webp', OUT + '/img/' + n + suf + '.webp')
    # export web
    for f in glob.glob(B + '/*.png'):
        n = os.path.basename(f)[:-4]; im = Image.open(f).convert('RGB')
        im.save(OUT + '/img/%s.webp' % n, quality=86); im.resize((800, int(im.height * 800 / im.width)), Image.LANCZOS).save(OUT + '/img/%s-800.webp' % n, quality=84)
        if n == 'cover':
            im.resize((480, 336), Image.LANCZOS).save(OUT + '/img/cover-480.webp', quality=82); im.resize((1200, 840)).save(OUT + '/img/og.jpg', quality=85)
    print('images', os.listdir(OUT + '/img'))

# ---------- 5. la page (source figée dans _src/cas_src, lue par etudes.py) ----------
if 'page' in ET:
    P = cfg['page']; tpl = open(SITE + '/_src/cas_src/ellipse-saison-2025-2026.html', encoding='utf8').read()
    head, tail = tpl[:tpl.index('<main')], tpl[tpl.index('</main>'):]
    head = head.replace('ellipse-saison-2025-2026', SL)
    head = re.sub(r'<title>.*?</title>', '<title>%s · Studio ES</title>' % P['titre'], head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + P['description'], head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + P['titre'], head)
    def sz(f): im = Image.open(OUT + '/img/' + f + '.webp'); return im.size
    def img(f, alt, cl='wide'):
        w, h = sz(f); return '<img data-r class="%s" src="img/%s.webp" width="%d" height="%d" alt="%s" loading="lazy">' % (cl, f, w, h, alt)
    ch = ''
    for i, c in enumerate(P['chapitres']):
        cls = 'ch f-p f-s' if i == 0 else ('ch f-n' if i % 2 else 'ch f-p')
        ims = ' '.join(img(f, a, cl) for f, a, cl in c['images'])
        ch += ('<section class="%s" aria-labelledby="c%d"> <div class="tx" data-r> <span class="n">%02d</span> <h2 class="d" id="c%d">%s <span class="se">%s</span></h2> <p>%s</p> </div> '
               '<div class="gal" tabindex="0" role="region" aria-label="Galerie"> %s </div> </section> ') % (cls, i + 1, i + 1, i + 1, c['titre'], c['se'], c['texte'], ims)
    sup = ''.join('<figure><img src="img/%s.webp" alt="%s" loading="lazy" decoding="async"><figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (f, b, b, s) for f, b, s in P['supports'])
    vois = ''.join('<a href="/projets/%s/"><img src="/projets/%s/img/cover-480.webp" alt="" loading="lazy" decoding="async" width="480" height="336"><span><b>%s</b><span>%s</span></span></a>' % (v, v, b, s) for v, b, s in P['voisins'])
    cover = sz('cover')
    main = ('<main> <section class="fh w f-n" aria-labelledby="t" style="--pc:%s;--pc2:%s"> <div class="tx"> <p class="fil"><a href="/">Studio ES</a><span>/</span><a href="/metiers/culture/">Culture</a></p> '
            '<h1 class="d" id="t">%s<span class="se">%s</span></h1> <div class="k">%s</div> <dl class="meta"> <div><dt>Intervention</dt><dd>%s</dd></div> <div><dt>Discipline</dt><dd>%s</dd></div> </dl> </div> '
            '<div class="cd" data-r> <div class="chip"><div class="win"><img src="img/cover.webp" srcset="img/cover-800.webp 800w, img/cover.webp 1400w" sizes="(max-width: 860px) 100vw, 60vw" width="%d" height="%d" fetchpriority="high" alt="%s"></div><div class="lab"><b>%s</b><span>%s</span><small>%s</small></div></div> </div> </section> '
            '<section class="bref f-p" aria-label="Le projet en bref"><div><dl><dt>Contexte</dt><dd>%s</dd></dl></div><div><dl><dt>Le travail réalisé</dt><dd>%s</dd></dl><p class="dis"><em style="--kc:#B5583F">Design graphique</em></p></div><div><dl><dt>Supports présentés</dt><dd class="nb">%d supports</dd></dl></div></section> '
            '<div class="w"> %s</div> <section class="cqd f-n" aria-labelledby="cqd" style="padding-top:0"><div class="w"><h2 class="d" id="cqd" data-r>Les supports <span class="se">présentés</span></h2></div> <div class="cqd-w" tabindex="0" role="region" aria-label="Livrables"><div class="mq" style="--ar:3/4">%s</div></div></section> '
            '<section class="end w f-p" aria-labelledby="fin"> <h2 class="d" id="fin" data-r>%s <span class="se">Chiffrée sous 48 heures</span></h2> <div class="bts" data-r> <a class="bt bt-a" href="/metiers/culture/#saison">Voir l’offre<span class="o"></span></a> <a class="bt bt-g" href="/#cal">Réserver un appel<span class="o"></span></a> </div> </section> '
            '<!--voisins--><section class="vois w" aria-labelledby="vois-t"><h2 class="d" id="vois-t">Autres projets</h2><div class="vois-g">%s</div></section><!--/voisins--></main>') % (
        P.get('pc','#1E3A5C'), P.get('pc2','#7FB2D9'), P['nom'], P['se'], ''.join('<span>%s</span>' % k for k in P['k']), P['intervention'], P['discipline'], cover[0], cover[1], P['alt_cover'], P['nom'], P['se'], P['k'][0],
        P['contexte'], P['travail'], len(P['supports']), ch, sup, P['fin'], vois)
    open(SITE + '/_src/cas_src/%s.html' % SL, 'w', encoding='utf8').write(head + main + tail[len('</main>'):])
    e = open(SITE + '/_src/etudes.py', encoding='utf8').read()
    l = [x for x in e.split('\n') if x.startswith('ETUDES = ')][0]
    if "'%s'" % SL not in l:
        e = e.replace(l, l.replace("'mjc-la-marelle'", "'%s', 'mjc-la-marelle'" % SL), 1)
    mo = {}
    if os.path.exists(OUT + '/mo/brochure.mp4'): mo[P.get('ch_brochure', 'La brochure')] = [('plan', 'brochure', P['alt_brochure'])]
    if os.path.exists(OUT + '/mo/declinaisons.mp4'): mo['Les déclinaisons'] = [('plan', 'declinaisons', P['alt_declinaisons'])]
    bloc = " '%s': {\n%s },\n" % (SL, ''.join("    %r: [('plan', %r, %r)],\n" % (k, v[0][1], v[0][2]) for k, v in mo.items()))
    e = re.sub(r" '%s': \{\n.*?\n \},\n" % re.escape(SL), '', e, flags=re.S)
    e = e.replace(" 'mjc-la-marelle': {", bloc + " 'mjc-la-marelle': {", 1)
    open(SITE + '/_src/etudes.py', 'w', encoding='utf8').write(e)
    print('page écrite')
