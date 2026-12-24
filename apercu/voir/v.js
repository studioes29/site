/* Charge un aperçu (fonction Supabase « apercu ») et le confie au moteur. */
(function () {
  'use strict';
  var FN = 'https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/apercu';
  var site = document.getElementById('site'), q = new URLSearchParams(location.search), id = q.get('a');
  function etat(titre, texte, lien) {
    site.innerHTML = '';
    var d = document.createElement('div'); d.className = 'etat';
    var c = document.createElement('div'), h = document.createElement('h1'), p = document.createElement('p');
    h.textContent = titre; p.textContent = texte; c.appendChild(h); c.appendChild(p);
    if (lien) { var a = document.createElement('a'); a.href = lien[1]; a.textContent = lien[0]; c.appendChild(a); }
    d.appendChild(c); site.appendChild(d);
  }
  function rendre(D) {
    var r = window.ApercuMoteur.rendre(site, D, { variante: q.has('v') ? +q.get('v') : undefined });
    document.title = (D.site && D.site.nom ? D.site.nom : 'Aperçu') + ' · Aperçu de site';
    var m = document.querySelector('meta[name=theme-color]') || document.head.appendChild(Object.assign(document.createElement('meta'), { name: 'theme-color' }));
    m.content = getComputedStyle(site).getPropertyValue('--bg') ? getComputedStyle(site).backgroundColor : '#141414';
    return r;
  }
  // démonstration dans le module « Votre site » : la page parente envoie les données, rien n'est demandé au serveur
  if (q.has('scene')) {
    site.innerHTML = '';
    // rien ne défile dans la démonstration : le doigt et la molette restent à la page qui l'accueille
    document.documentElement.style.overflow = document.body.style.overflow = 'hidden';
    addEventListener('message', function (e) {
      if (e.source !== parent || !e.data) return;
      if (e.data.apercu) window.ApercuMoteur.rendre(site, e.data.apercu, { commande: false, variante: 0, scene: true, vu: function () { parent.postMessage({ apercuVu: true }, '*'); } });
      if ('pointeur' in e.data && site._mat) {
        var p = e.data.pointeur, b = site._mat.cadre.getBoundingClientRect();
        if (p) site._mat.i.pointeur((p[0] * innerWidth - b.left) / b.width, (p[1] * innerHeight - b.top) / b.height); else site._mat.i.pointeur(null);
      }
    });
    parent.postMessage({ apercuPret: true }, '*');
    return;
  }
  if (q.has('demo') || !id) {
    fetch('demo.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(rendre)
      .catch(function () { etat('Aperçu introuvable', 'Ce lien ne correspond à aucun aperçu.', ['Préparer un aperçu', '/metiers/sites/#apercu']); });
    return;
  }
  fetch(FN + '?a=' + encodeURIComponent(id)).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j, st: r.status }; }); }).then(function (x) {
    if (x.ok && x.j && x.j.site) return rendre(x.j);
    if (x.st === 410) return etat('Cet aperçu a expiré', 'Les aperçus restent visibles trente jours. Le site, lui, peut toujours être réalisé.', ['Contacter Studio ES', 'https://studioes.fr/#contact']);
    etat('Aperçu introuvable', 'Ce lien ne correspond à aucun aperçu. Vérifiez qu’il est complet.', ['Préparer un aperçu', '/metiers/sites/#apercu']);
  }).catch(function () { etat('Connexion interrompue', 'L’aperçu n’a pas pu être chargé. Réessayez dans un instant.', ['Recharger', location.href]); });
})();
