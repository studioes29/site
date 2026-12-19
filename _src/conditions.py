# ---------- Conditions générales : le socle commun du site. Source unique du texte : conditions/cgv.js (lue aussi par les devis) ----------
import subprocess as _sp, unicodedata as _ud, html
_cg = json.loads(_sp.check_output(['node', '-e', 'const vm=require("vm"),fs=require("fs");const c={window:{}};vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),c);process.stdout.write(JSON.stringify(c.window))', os.path.join(D, '..', 'conditions', 'cgv.js')]).decode('utf8'))
def _ancre(t):
    t = _ud.normalize('NFD', t.lower()); t = ''.join(ch for ch in t if not _ud.combining(ch))
    t = re.sub(r'^\d+\.\s*', '', t); return re.sub(r'[^a-z0-9]+', '-', t).strip('-')
def _e(s): return html.escape(s.replace("'", '’'), quote=False).replace(' :', '&nbsp;:').replace(' ;', '&nbsp;;').replace(' ?', '&nbsp;?')
_an, _mo, _jo = _cg['STUDIO_CGV_VERSION'].split('-')
_ver = '%d %s %s' % (int(_jo), ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'][int(_mo) - 1], _an)
_arts = _cg['STUDIO_CGV']
_som = ''.join('<li><a href="#%s">%s</a></li>' % (_ancre(a[0]), _e(re.sub(r'^\d+\.\s*', '', a[0]))) for a in _arts)
_txt = ''.join('<section class="cg-a" id="%s"><h2>%s</h2>%s</section>' % (_ancre(a[0]), _e(a[0]), ''.join('<p>%s</p>' % _e(p) for p in a[1])) for a in _arts)
_cgh = ('<section class="sec feuille cg-h u-noir" data-dark aria-labelledby="h1"><div class="w">'
        '<p class="fil"><a href="/">Studio ES</a><span>/</span><span>Conditions générales</span></p>'
        '<h1 class="d" id="h1">Conditions générales<span class="it">de vente</span></h1>'
        '<p class="cg-i">%s</p><p class="cg-v">Version du %s</p></div></section>'
        '<section class="sec feuille cg-f u-papier" aria-label="Articles"><div class="w cg-g">'
        '<nav class="cg-s" aria-label="Sommaire"><p>Sommaire</p><ol>%s</ol></nav><div class="cg-t">%s</div></div></section>') % (_e(_cg['STUDIO_CGV_INTRO']), _ver, _som, _txt)
if re.search('[\u2013\u2014]', _cgh): raise SystemExit('Tiret long ou demi-cadratin dans cgv.js')
page('conditions', 'Conditions générales de vente · Studio ES', 'Les conditions générales de vente de Studio ES : devis, commande, délais, photographie, sites et outils, propriété intellectuelle, paiement.',
     'https://studioes.fr/conditions/', AG(_cgh))
