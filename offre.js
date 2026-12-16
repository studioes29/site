/* Modules d'offre : la saison (page Culture) et l'audit. Les prix sont ceux affichés sur la page.
   Le nombre se choisit sur une réglette graduée : un curseur natif, habillé d'un trait par unité. */
(function () {
  var nb = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €' }
  document.querySelectorAll('[data-rg]').forEach(function (z) {
    var r = z.querySelector('.rg-r')
    var peindre = function () {
      var v = +r.value
      z.style.setProperty('--p', ((v - r.min) / (r.max - r.min) * 100) + '%')
      document.querySelectorAll('[data-v="' + r.id + '"]').forEach(function (e) { e.textContent = v })
      document.querySelectorAll('[data-pl="' + r.id + '"]').forEach(function (e) { e.hidden = v < 2 })
    }
    r.addEventListener('input', peindre); peindre()
  })
  var sz = document.querySelector('[data-sz]')
  if (sz) {
    var n = sz.querySelector('#sz-n'), p = sz.querySelector('#sz-p'), bro = sz.querySelector('[data-b=bro]'), dec = sz.querySelector('[data-b=dec]')
    var px = function (k) { return sz.querySelector('[data-px=' + k + ']') }
    var maj = function (e) {
      // au moins un bloc reste coché : décocher le dernier recoche l'autre
      if (!bro.checked && !dec.checked) { (e && e.target === bro ? dec : bro).checked = true }
      var d = 1490 + Math.max(0, +n.value - 10) * 75, ph = +p.value * 350
      px('dec').textContent = nb(d); px('ph').textContent = nb(ph)
      sz.querySelector('[data-tot]').textContent = nb((bro.checked ? 1490 : 0) + (dec.checked ? d : 0) + ph)
    }
    ;[bro, dec].forEach(function (x) { x.addEventListener('change', maj) }); [n, p].forEach(function (x) { x.addEventListener('input', maj) }); maj()
  }
  var au = document.querySelector('[data-au]')
  if (au) {
    var s = au.querySelector('#au-n'), syn = au.querySelector('[data-syn]')
    var majA = function () {
      var v = +s.value, y = v >= 2 ? 450 : 0
      au.querySelector('[data-px=sv]').textContent = nb(v * 450); au.querySelector('[data-px=sy]').textContent = nb(y)
      syn.style.opacity = y ? '' : '.5'
      au.querySelector('[data-tot]').textContent = nb(v * 450 + y)
    }
    s.addEventListener('input', majA); majA()
  }
  var tq = document.querySelector('[data-tq]')
  if (tq) {
    var liste = tq.querySelector('[data-liste]'), vide = tq.querySelector('[data-vide]'), tot = tq.querySelector('[data-tot]'), mois = tq.querySelector('[data-mois]'), lib = tq.querySelector('[data-lib]'), vu = 0, anim
    var lignes = [].slice.call(tq.querySelectorAll('.tl'))
    var compter = function (de, a) {
      // le total défile jusqu'à sa nouvelle valeur, sauf si la personne a demandé moins d'animations
      cancelAnimationFrame(anim)
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) { tot.textContent = nb(a); return }
      var t0 = performance.now()
      var pas = function (t) { var x = Math.min(1, (t - t0) / 450), e = 1 - Math.pow(1 - x, 3); tot.textContent = nb(Math.round(de + (a - de) * e)); if (x < 1) anim = requestAnimationFrame(pas) }
      anim = requestAnimationFrame(pas)
    }
    var majT = function () {
      var une = 0, parMois = 0, des = false, desM = false; liste.textContent = ''
      lignes.forEach(function (l) {
        if (l.getAttribute('aria-pressed') !== 'true') return
        var p = +l.dataset.p, m = l.dataset.m === '1'
        if (m) parMois += p; else une += p
        if (l.dataset.d === '1') { if (m) desM = true; else des = true }
        var li = document.createElement('li'), s = document.createElement('span'), b = document.createElement('b')
        s.textContent = l.dataset.n; b.textContent = (l.dataset.d === '1' ? 'dès ' : '') + nb(p) + (m ? ' par mois' : ''); li.appendChild(s); li.appendChild(b); liste.appendChild(li)
      })
      vide.hidden = liste.children.length > 0
      lib.textContent = des ? 'Total, à partir de' : 'Total'
      compter(vu, une); vu = une
      mois.hidden = !parMois; mois.textContent = parMois ? 'puis ' + (desM ? 'dès ' : '') + nb(parMois) + ' par mois' : ''
    }
    lignes.forEach(function (l) { l.addEventListener('click', function () { l.setAttribute('aria-pressed', l.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); majT() }) })
  }
})()
