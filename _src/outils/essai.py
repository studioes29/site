"""Pages préparées après une livraison notée dans Hors-champ : en essai (non référencées, sans lien) puis publiées après validation.
Le registre est _src/essais.json ; build.py construit ces pages en noindex et ne les cite nulle part.
  python3 _src/outils/essai.py photos <dossier de photos> <id> "<Nom>" <scene|public> "<Festival 2027>"   prépare une galerie /<id>/
  python3 _src/outils/essai.py projet <slug>       met en essai une fiche déjà écrite (fiches.py, projets.py, etudes.py)
  python3 _src/outils/essai.py publier <id|slug> [...]    page référencée, carte dans les rangées du site
  python3 _src/outils/essai.py retirer <id|slug> [...]    sort du registre des essais et liste ce qui reste à effacer
Relancer ensuite la construction (voir _src/FICHE-AUTO.md)."""
import json, os, re, sys, glob, io
from PIL import Image, ImageOps, ImageCms
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F = os.path.join(R, '_src/essais.json')
E = json.load(open(F, encoding='utf8')); quoi, args = sys.argv[1], sys.argv[2:]
def ecrit(): open(F, 'w', encoding='utf8').write(json.dumps(E, ensure_ascii=False, indent=1) + '\n')
def reps():
    s = open(os.path.join(R, 'reps.js'), encoding='utf8').read(); i, j = s.index('['), s.index('];'); k = s.index('{', s.index('window.RAT=')); m = s.index('};', k)
    return json.loads(s[i:j + 1]), json.loads(s[k:m + 1])
if quoi == 'photos':
    d, i, t, k, fest = args; assert re.fullmatch(r'[a-z0-9-]+', i) and k in ('scene', 'public')
    assert not os.path.exists(os.path.join(R, i)) or any(x['id'] == i for x in E['reportages']), 'la page /%s/ existe déjà : ajouter l\'année à l\'identifiant' % i
    L = sorted(x for x in glob.glob(os.path.join(d, '*')) if x.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))); assert L, 'aucune photo'; ph = []
    for n, f in enumerate(L, 1):
        im = Image.open(f); p = im.info.get('icc_profile'); im = ImageOps.exif_transpose(im).convert('RGB')
        if p: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(p)), ImageCms.createProfile('sRGB'))
        nom = '%s-%d' % (i, n); g = im.copy(); g.thumbnail((1600, 1100), Image.LANCZOS); g.save(os.path.join(R, 'p', nom + '.jpg'), quality=86, optimize=True, progressive=True)
        im.resize((640, round(640 * im.height / im.width)), Image.LANCZOS).save(os.path.join(R, 'p/t', nom + '.webp'), quality=82, method=6); ph.append(nom)
    E['reportages'] = [x for x in E['reportages'] if x['id'] != i] + [{'id': i, 't': t.replace("'", '’'), 'k': k, 'fest': fest.replace("'", '’'), 'ph': ph}]; ecrit(); print('en essai : /%s/, %d photos' % (i, len(ph)))
elif quoi == 'projet':
    for s in args:
        assert os.path.exists(os.path.join(R, 'projets', s, 'img', 'carte.webp')), 'aperçu projets/%s/img/carte.webp manquant' % s
        if s not in E['projets']: E['projets'].append(s)
    ecrit(); print('en essai :', ', '.join(args))
elif quoi in ('publier', 'retirer'):
    N = [x for x in E['reportages'] if x['id'] in args]; absents = set(args) - {x['id'] for x in N} - set(E['projets']); assert not absents, 'pas en essai : %s' % absents
    if N and quoi == 'publier':
        L, RAT = reps(); L = N + [x for x in L if x['id'] not in args]
        for x in N:
            for p in x['ph']: w, h = Image.open(os.path.join(R, 'p', p + '.jpg')).size; RAT[p] = round(w / h, 3)
        c = dict(ensure_ascii=False, separators=(',', ':'))
        open(os.path.join(R, 'reps.js'), 'w', encoding='utf8').write('window.REPS=' + json.dumps(L, **c) + ';\n\nwindow.RAT=' + json.dumps(RAT, **c) + ';\n')
        t = os.path.join(R, '_src/tpl.html'); s = open(t, encoding='utf8').read(); v = int(re.search(r'reps\.js\?v=(\d+)', s).group(1)); nv = 'reps.js?v=%d' % (v + 1)
        for f in [t] + glob.glob(os.path.join(R, '**/index.html'), recursive=True):
            s = open(f, encoding='utf8').read(); z = re.sub(r'reps\.js\?v=\d+', nv, s)
            if z != s: open(f, 'w', encoding='utf8').write(z)
    E['reportages'] = [x for x in E['reportages'] if x['id'] not in args]; E['projets'] = [s for s in E['projets'] if s not in args]; ecrit()
    if quoi == 'retirer': print('à effacer :', ', '.join('%s/, p/%s-*, p/t/%s-*' % (x['id'], x['id'], x['id']) for x in N) or 'projets/<slug>/ et ses lignes dans fiches.py, projets.py, etudes.py')
    else: print('publié :', ', '.join(args))
