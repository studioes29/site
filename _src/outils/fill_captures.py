"""Captures et maquettes du site Fill pour studioes.fr (accueil, page projet, rubriques, images de partage).
Le site Fill doit tourner en local : cd <dépôt fill> && python3 -m http.server 8793
Usage : python3 _src/outils/fill_captures.py            refait toutes les images"""
import base64, os, sys, json
from playwright.sync_api import sync_playwright
from PIL import Image
S = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
B, T = 'http://localhost:8793/', '/tmp/fill-cap/'; os.makedirs(T, exist_ok=True)
CH = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None

# un bilan d'exemple, sur la commune fictive des exemples du site
def bilan():
    from datetime import date, timedelta
    a = date.today(); an = a.year + 1
    j = lambda n: (a + timedelta(days=n)).isoformat()
    f = lambda s: '%d %s' % (int(s[8:]), 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()[int(s[5:7]) - 1])
    L = 'https://www.mairie-lanvizec.fr/'
    return {'id': 'exemple', 'profil': 'commune', 'nom': 'Lanvizec', 'site': L, 'url': L, 'le': j(0), 'habitants': 3200, 'reponses': {}, 'couleurs': ['#1f2fd0', '#ffd21f', '#e5362c'],
        'lues': [{'url': L, 'quoi': x} for x in ('Accueil', 'Actualités', 'Agenda', 'Publications')],
        'constats': [
            {'cle': 'actu', 'titre': 'Actualités du site', 'etat': 'moyen', 'texte': 'La plus récente que nous ayons lue\u00a0: «\u00a0Rue du Môle, on refait les pavés\u00a0», le %s. Un rythme plus régulier rassure les visiteurs.' % f(j(-47)), 'source': L},
            {'cle': 'agenda', 'titre': 'Agenda', 'etat': 'ok', 'texte': 'Prochain rendez-vous\u00a0: «\u00a0Cérémonie des vœux\u00a0», %s à 18\u00a0h\u00a030. Au moins 3 autres sont annoncés.' % f(j(17)), 'source': L},
            {'cle': 'reseaux', 'titre': 'Réseaux sociaux', 'etat': 'alerte', 'declare': True, 'texte': 'Facebook\u00a0: lien présent sur le site. D’après vous, dernière publication il y a plus de trois mois.'},
            {'cle': 'lettre', 'titre': 'Lettre d’information', 'etat': 'moyen', 'declare': True, 'texte': 'Vous n’en envoyez pas. Les actualités déjà publiées suffisent à en remplir une chaque mois.'},
            {'cle': 'bulletin', 'titre': 'Bulletin ou magazine', 'etat': 'ok', 'texte': 'Dernier numéro trouvé\u00a0: «\u00a0Lanvizec, le bulletin n° 41\u00a0», mis en ligne en octobre.', 'source': L}],
        'priorites': [{'cle': 'evenement', 'lien': L + 'voeux', 'titre': 'Annoncer «\u00a0Cérémonie des vœux\u00a0»', 'texte': 'Une affiche, une publication dix jours avant, un rappel la veille, puis le retour en images.'},
                      {'cle': 'reseaux', 'titre': 'Publier chaque semaine sur vos réseaux', 'texte': 'Texte et visuel adaptés à chaque compte, programmés après votre accord.'}],
        'formule': {'id': 'regulier', 'raison': 'Commune de 2\u00a0000 à 8\u00a0000 habitants\u00a0: une présence chaque semaine.'},
        'evenements': [{'titre': 'Cérémonie des vœux', 'lien': L + 'voeux', 'debut': j(17), 'fin': j(17), 'heure': '18 h 30', 'lieu': 'Salle du Port'}, {'titre': 'Atelier vélo', 'lien': L + 'velo', 'debut': j(25), 'fin': j(25), 'heure': '14 h'}],
        'actus': [{'titre': 'Rue du Môle, on refait les pavés', 'date': j(-47), 'lien': L}]}

BAR = '<div style="position:absolute;left:0;right:0;top:0;height:46px;display:flex;justify-content:space-between;align-items:center;padding:8px 30px 0;font:600 16px Inter Tight,sans-serif;color:%s;z-index:9"><span>9:41</span><svg width="66" height="14" viewBox="0 0 66 14" fill="%s"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="6" width="3" height="7" rx="1"/><rect x="10" y="3" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="13" rx="1"/><rect x="38" y="1" width="24" height="12" rx="4"/></svg></div>'

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CH)
        def ctx(w, h, e, mob): 
            c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=e, is_mobile=mob, has_touch=mob, locale='fr-FR', bypass_csp=True)
            c.route('**/functions/v1/**', lambda r, q=None: r.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*'}, json=bilan())); return c
        PG = {'accueil': ('', None), 'creations': ('exemples/', None), 'collectivites': ('collectivites/', None), 'formules': ('formules/', None), 'relais': ('relais/', None),
              'fonctionnement': ('fonctionnement/', None), 'calendrier': ('calendrier/', 'cal'), 'simulateur': ('simulateur/', 'sim'), 'bilan': ('diagnostic-express/?d=exemple', None), 'publication': ('diagnostic-express/?d=exemple', 'pub')}
        def pose(x, q, f):
            x.goto(B + q); x.wait_for_timeout(2600)
            if f == 'sim': x.get_by_text('Commune', exact=True).first.click(); x.wait_for_timeout(900)
            if f == 'cal':
                n = x.locator('.tr-m li button')
                for i in (0, 1, 3, 4): n.nth(i).click()
                x.wait_for_timeout(900)
            if f == 'pub': x.evaluate("scrollTo({top:document.querySelector('.bl-4').getBoundingClientRect().top+scrollY-(innerWidth<600?14:40),behavior:'instant'})"); x.wait_for_timeout(700)
        d = ctx(1440, 900, 1600 / 1440, False).new_page(); m = ctx(390, 844, 2, True).new_page()
        for k, (q, f) in PG.items():
            pose(d, q, f); d.screenshot(path=T + 'd-%s.png' % k); pose(m, q, f); m.screenshot(path=T + 'm-%s.png' % k)
        x = ctx(1440, 800, 1, False).new_page(); pose(x, '', None); x.screenshot(path=T + 'large.png')
        # maquettes
        u = lambda f: 'data:image/png;base64,' + base64.b64encode(open(T + f, 'rb').read()).decode()
        tel = lambda f, w, st, c='#1a1a1a': '<div style="position:absolute;width:%dpx;%s;border-radius:%.1fpx;padding:%.1fpx;background:#0f0f0f;box-shadow:0 60px 90px -40px rgba(26,20,60,.55),0 0 0 1.5px #3a3a3a"><div style="position:relative;border-radius:%.1fpx;overflow:hidden;aspect-ratio:390/844"><img src="%s" style="width:100%%;display:block"></div></div>' % (w, st, w * .135, w * .026, w * .11, u(f))
        ord_ = lambda f, w, st: '<div style="position:absolute;width:%dpx;%s;border-radius:%dpx;overflow:hidden;background:#111;box-shadow:0 70px 110px -50px rgba(26,20,60,.6)"><div style="height:%dpx;display:flex;gap:%dpx;align-items:center;padding-left:%dpx">%s</div><img src="%s" style="width:100%%;display:block"></div>' % (w, st, w // 60, w // 36, w // 130, w // 60, ''.join('<i style="width:%dpx;height:%dpx;border-radius:9px;background:#4a4a4a"></i>' % (w // 110, w // 110) for _ in range(3)), u(f))
        tx = B + 'assets/n/i/t_doux.webp'
        def comp(nom, w, h, fond, corps, ech=1):
            c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=ech); y = c.new_page(); y.goto(B + 'robots.txt')
            y.set_content('<body style="margin:0;width:%dpx;height:%dpx;position:relative;overflow:hidden;background:%s url(%s) 0 0/1024px;background-blend-mode:multiply">%s</body>' % (w, h, fond, tx, corps)); y.wait_for_timeout(700); y.screenshot(path=T + nom + '.png'); c.close()
        comp('cover', 1400, 980, '#B8A4FF', ord_('d-accueil.png', 1120, 'left:70px;top:112px') + tel('m-creations.png', 268, 'right:86px;top:330px'))
        comp('og', 1200, 630, '#B8A4FF', ord_('d-accueil.png', 900, 'left:60px;top:64px') + tel('m-creations.png', 236, 'right:74px;top:96px'))
        comp('carte', 960, 1200, '#B8A4FF', tel('m-formules.png', 400, 'left:96px;top:150px;transform:rotate(-7deg)') + tel('m-accueil.png', 430, 'left:420px;top:240px;transform:rotate(6deg)'))
        logo = '<svg viewBox="0 0 1376 720" style="position:absolute;left:50%;top:50%;width:900px;transform:translate(-50%,-50%)"><g fill="#1A1A1A"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="#B8A4FF" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="#FF8A6B" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g></svg>'
        comp('marque', 1600, 1000, '#F8F5F2', logo)
        # barre d'état posée sur les captures présentées dans un téléphone
        b.close()
    O = S + 'projets/fill/img/'
    def sort(src, dst, w=None, h=None, q=82):
        im = Image.open(T + src).convert('RGB')
        if w: im = im.resize((w, h or round(im.height * w / im.width)), Image.LANCZOS)
        im.save(S + dst, **({'quality': 86, 'optimize': True} if dst.endswith('jpg') else {'quality': q, 'method': 6})); return im.size
    for k in ('accueil', 'creations', 'collectivites', 'formules', 'relais', 'fonctionnement', 'calendrier', 'simulateur', 'bilan', 'publication'):
        sort('d-%s.png' % k, 'projets/fill/img/d-%s.webp' % k, 1600, 1000); sort('d-%s.png' % k, 'projets/fill/img/d-%s-800.webp' % k, 800, 500)
        for r in 'mt': sort('m-%s.png' % k, 'projets/fill/img/%s-%s.webp' % (r, k), 600, 1298)
    sort('d-accueil.png', 'projets/fill/img/d-accueil-480.webp', 480, 300)
    for n, l in (('cover', (1400, 800, 480)), ('carte', (960, 480))):
        for w in l: sort(n + '.png', 'projets/fill/img/%s%s.webp' % (n, '' if w == l[0] else '-%d' % w), w)
    sort('marque.png', 'projets/fill/img/marque.webp', 1600)
    sort('og.png', 'projets/fill/img/og.jpg', 1200, 630)
    sort('large.png', 'accueil/f_site.webp', 1200, 667); sort('m-accueil.png', 'accueil/f_mobile.webp', 450)
    sort('d-accueil.png', 'images/fill-site.webp', 1440, 900); sort('d-accueil.png', 'images/fill-site-800.webp', 800, 500); sort('m-accueil.png', 'images/fill-mobile.webp', 390, 844)
    print('images refaites')
if __name__ == '__main__': main()
