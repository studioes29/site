/* Résiliation d'un suivi : contrat, récapitulatif, confirmation. L'envoi passe par le service de formulaires, qui adresse l'accusé de réception. */
(function () {
  var c = document.getElementById('rz'); if (!c) return
  var f = c.querySelector('form'), $ = function (i) { return document.getElementById(i) }
  var jour = function (d) { return d.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ') }
  var iso = function (d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2) }
  var mini = new Date(); mini.setMonth(mini.getMonth() + 1)
  $('rz-date').min = iso(mini)
  var fin = mini, voulue = ''
  var pose = function (k, v) { c.querySelectorAll('[data-r=' + k + ']').forEach(function (e) { e.textContent = v }) }
  var etape = function (n) {
    c.dataset.e = n
    c.querySelectorAll('.rz-e').forEach(function (e) { e.classList.toggle('on', +e.dataset.n === n) })
    if (c.getBoundingClientRect().top < 70) c.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
  f.addEventListener('submit', function (e) {
    e.preventDefault()
    var ok = true
    ;['rz-nom', 'rz-mail', 'rz-site'].forEach(function (i) { var x = $(i), bon = x.value.trim() && x.checkValidity(); x.classList.toggle('ko', !bon); if (!bon && ok) { x.focus(); ok = false } })
    if (!ok) return
    var d = $('rz-date').value ? new Date($('rz-date').value + 'T12:00') : mini
    voulue = d > mini ? iso(d) : ''; fin = d > mini ? d : mini
    pose('nom', $('rz-nom').value.trim()); pose('mail', $('rz-mail').value.trim()); pose('site', $('rz-site').value.trim()); pose('fin', jour(fin))
    etape(2)
  })
  c.querySelector('[data-retour]').addEventListener('click', function () { etape(1) })
  var bt = c.querySelector('[data-conf]'), err = c.querySelector('[data-err]')
  bt.addEventListener('click', function () {
    bt.disabled = true; err.hidden = true
    fetch('https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/formulaire', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ _subject: 'Résiliation d’un suivi', _type: 'resiliation', _fin: voulue, _honey: (f.querySelector('[name=_honey]') || {}).value || '', Nom: $('rz-nom').value.trim(), Email: $('rz-mail').value.trim(), Contrat: $('rz-site').value.trim(), 'Fin du suivi': jour(fin) })
    }).then(function (r) { if (!r.ok) throw new Error('envoi'); etape(3) })
      .catch(function () { bt.disabled = false; err.innerHTML = 'L’envoi n’a pas abouti. Réessayez, ou écrivez à <a href="mailto:contact@studioes.fr">contact@studioes.fr</a>.'; err.hidden = false })
  })
})()
