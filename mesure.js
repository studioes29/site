/* Studio ES : mesure d'usage, sans cookie (GoatCounter). Un événement par geste utile, compté une seule fois par page vue :
   choix d'une formule ou d'un filtre, blocs du module Saison, lignes des tarifs, étapes de la carte de contact, « Voir tout », menu, liens de contact. */
(() => {
  const vus = new Set();
  const page = (location.pathname.replace(/^\/|\/$/g, '') || 'accueil').replace(/^metiers\//, '');
  const net = t => String(t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
  const compte = (cle, titre) => { if (vus.has(cle)) return; vus.add(cle);
    try { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: cle, title: titre || cle, event: true }); } catch (e) {} };
  window.esMesure = compte;
  const horsApp = !document.querySelector('script[src*="/app.js"]');  // l'accueil n'a pas le script commun, qui compte déjà Fill et l'agenda
  document.addEventListener('click', e => {
    const t = e.target.closest('a, button, label'); if (!t) return;
    const h = t.getAttribute('href') || '';
    if (h.startsWith('mailto:')) return compte('contact/mail', 'Contact : e-mail');
    if (h.startsWith('tel:')) return compte('contact/telephone', 'Contact : téléphone');
    if (h.includes('instagram.com')) return compte('contact/instagram', 'Contact : Instagram');
    if (horsApp && h.startsWith('https://fill.studioes.fr')) return compte('fill', 'Vers Fill');
    if (horsApp && h.includes('cal.com')) return compte('rdv-ouvert', 'Ouverture de l’agenda');
    if (t.matches('.burger, .bulle')) return compte('menu/' + page, 'Menu ouvert : ' + page);
    if (t.matches('.tl-b')) { const l = t.closest('.tl'); return compte('tarifs/' + (l && l.dataset.id || net(t.textContent)), 'Tarifs : ' + (l && l.dataset.n || '')); }
    if (t.matches('label.ck')) { const i = document.getElementById(t.htmlFor); return compte('module/' + page + '/' + (i && i.dataset.b || net(t.textContent)), 'Module ' + page + ' : ' + net(t.textContent)); }
    if (t.matches('.cc-b')) { const f = t.closest('form'), n = f && f.querySelector('.lab-d em'); const k = n ? parseInt(n.textContent, 10) : 0; return compte('contact/etape-' + k, 'Carte de contact : étape ' + k + ' validée'); }
    if (t.matches('.et-s')) { const n = document.querySelector('#ecrire .et-n'); const k = n ? (n.textContent.match(/\d+/) || [0])[0] : 0; return compte('devis-etape-' + k, 'Devis : étape ' + k + ' validée'); }
    if (t.closest('.stp')) return compte('module/' + page + '/quantite', 'Module ' + page + ' : quantité');
    if (t.tagName === 'BUTTON' && /^voir (tout|plus)/i.test(t.textContent.trim())) return compte('voir-tout/' + page, 'Voir tout : ' + page);
    if (t.tagName === 'BUTTON' && t.hasAttribute('aria-pressed') && t.closest('main') && !t.closest('form.cc')) {
      const n = t.querySelector('h3, b, .d'); const nom = net((n ? n.textContent : t.textContent).replace(/\d+\s*$/, ''));
      return compte('choix/' + page + '/' + nom, 'Choix : ' + page + ' / ' + nom); }
    if (t.hasAttribute('data-est')) return compte('devis-ouvert/' + page, 'Devis demandé depuis : ' + page);
  }, true);
})();
