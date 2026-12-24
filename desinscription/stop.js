/* Confirmation de désinscription des envois de Studio ES et de Fill.
   La page ne fait rien à l'ouverture : seule la personne qui appuie sur « Confirmer » est désinscrite.
   Les filtres de sécurité des messageries ouvrent tous les liens d'un mail, mais n'appuient pas sur un bouton. */
(function () {
  var q = new URLSearchParams(location.search), $ = function (i) { return document.getElementById(i); };
  var e = (q.get('e') || '').trim().toLowerCase(), s = q.get('s') || '', ok = $('ok'), mot = ok.querySelector('span');
  var secours = 'répondez simplement « stop » au message reçu, ou écrivez à contact@studioes.fr.';
  function titre(t, suite) { var em = document.createElement('em'); em.textContent = suite; $('titre').className = ''; $('titre').textContent = t; $('titre').appendChild(em); }
  function dire(x) { $('texte').textContent = x; $('texte').hidden = !x; }
  function invalide() { ok.hidden = $('infos').hidden = true; titre('Oups', 'ce lien n’est plus valable'); dire('Pour ne plus recevoir de message, ' + secours); }

  if (!e || e.indexOf('@') < 0 || !s || q.get('invalide')) return invalide();
  $('adr').textContent = e;
  $('infos').hidden = ok.hidden = false;

  ok.addEventListener('click', function () {
    ok.disabled = true; mot.textContent = 'Un instant'; dire('');
    fetch('https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/desinscription?e=' + encodeURIComponent(e) + '&s=' + encodeURIComponent(s), { method: 'POST' })
      .then(function (r) { return r.json().then(function (j) { return r.ok && j && j.ok === true; }); })
      .then(function (bien) {
        if (!bien) return invalide();
        ok.hidden = true; titre('C’est noté', 'plus de message de notre part'); document.body.classList.add('ok');
      })
      .catch(function () { ok.disabled = false; mot.textContent = 'Réessayer'; dire('La confirmation n’a pas abouti. Réessayez dans un instant, ou ' + secours); });
  });
})();
