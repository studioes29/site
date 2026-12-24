/* Modules d'offre : la saison (page Culture) et l'audit. Les prix sont ceux affichés sur la page.
   Le nombre se choisit sur une réglette graduée : un curseur natif, habillé d'un trait par unité. */
(function () {
  var nb = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €' }
  // compteurs : moins, plus, ou le nombre tapé ; un appui prolongé fait défiler
  document.querySelectorAll('[data-stp]').forEach(function (z) {
    var i = z.querySelector('input'), t
    var pose = function (v) { v = Math.max(+i.min, Math.min(+i.max, Math.round(v) || 0)); i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })) }
    z.querySelectorAll('button').forEach(function (b) {
      var pas = function () { pose(+i.value + +b.dataset.d) }
      var stop = function () { clearTimeout(t); clearInterval(t) }
      b.addEventListener('click', function (e) { if (e.detail === 0) pas() })
      b.addEventListener('pointerdown', function () { pas(); stop(); t = setTimeout(function () { t = setInterval(pas, 70) }, 420) })
      ;['pointerup', 'pointerleave', 'pointercancel'].forEach(function (x) { b.addEventListener(x, stop) })
    })
    i.addEventListener('change', function () { pose(+i.value) })
    i.addEventListener('focus', function () { i.select() })
  })
  var sz = document.querySelector('[data-sz]')
  if (sz) {
    var n = sz.querySelector('#sz-n'), p = sz.querySelector('#sz-p'), bro = sz.querySelector('[data-b=bro]'), dec = sz.querySelector('[data-b=dec]'), phc = sz.querySelector('[data-b=ph]')
    var px = function (k) { return sz.querySelector('[data-px=' + k + ']') }
    var maj = function (e) {
      // au moins un bloc reste coché : décocher le dernier recoche l'autre
      // la photographie se coche comme les autres blocs : cochée, elle part d'une soirée ; à zéro, elle se décoche
      if (e && e.target === phc) { p.value = phc.checked ? Math.max(1, +p.value) : 0 } else phc.checked = +p.value > 0
      if (!bro.checked && !dec.checked && !phc.checked) { (e && e.target === bro ? dec : bro).checked = true }
      var qe = sz.querySelector('[data-evt]'); if (qe) qe.hidden = !dec.checked
      var d = 1490 + Math.max(0, +n.value - 10) * 75, ph = +p.value * 350
      px('dec').textContent = nb(d); px('ph').textContent = nb(ph)
      sz.querySelector('[data-tot]').textContent = nb((bro.checked ? 1490 : 0) + (dec.checked ? d : 0) + ph)
    }
    ;[bro, dec, phc].forEach(function (x) { x.addEventListener('change', maj) }); [n, p].forEach(function (x) { x.addEventListener('input', maj) }); maj()
  }
  var au = document.querySelector('[data-au]')
  if (au) {
    var s = au.querySelector('#au-n'), syn = au.querySelector('[data-syn]')
    var majA = function () {
      var v = +s.value, y = v >= 2 ? 450 : 0
      au.querySelector('[data-px=sv]').textContent = nb(v * 450); au.querySelector('[data-px=sy]').textContent = nb(y)
      syn.classList.toggle('off', !y)
      au.querySelector('[data-tot]').textContent = nb(v * 450 + y)
    }
    s.addEventListener('input', majA); majA()
  }
  var tq = document.querySelector('[data-tq]')
  if (tq) {
    var liste = tq.querySelector('[data-liste]'), vide = tq.querySelector('[data-vide]'), tot = tq.querySelector('[data-tot]'), mois = tq.querySelector('[data-mois]'), lib = tq.querySelector('[data-lib]'), vu = 0, anim
    var lignes = [].slice.call(tq.querySelectorAll('.tl'))
    ;(function () { var e = tq.querySelector('.tk [data-est]'); if (e && e.firstChild && e.firstChild.nodeType === 3) e.firstChild.nodeValue = 'Écrire au studio ' })()
    // le total suit la lecture, comme un panier : il s'efface quand le devis complet est à l'écran
    var barre = tq.querySelector('[data-barre]'), choisi = false, vuK = false
    var montre = function () { if (barre) barre.hidden = !choisi || vuK }
    if (barre && 'IntersectionObserver' in window) new IntersectionObserver(function (es) { vuK = es[0].isIntersecting; montre() }, { threshold: .35 }).observe(tq.querySelector('.tk'))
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
        if (!on(l)) return
        var n = l._q || 1, p = +l.dataset.p * n, m = l.dataset.m === '1'
        if (m) parMois += p; else une += p
        if (l.dataset.d === '1') { if (m) desM = true; else des = true }
        var li = document.createElement('li'), s = document.createElement('span'), b = document.createElement('b')
        s.textContent = l.dataset.n + (n > 1 ? ' × ' + n : ''); b.textContent = (l.dataset.d === '1' ? 'dès ' : '') + nb(p) + (m ? ' par mois' : ''); li.appendChild(s); li.appendChild(b); liste.appendChild(li)
      })
      vide.hidden = liste.children.length > 0
      var est = tq.querySelector('.tk [data-est]'); if (est && est.firstChild && est.firstChild.nodeType === 3) est.firstChild.nodeValue = liste.children.length ? 'Demander ce devis ' : 'Écrire au studio '
      lib.textContent = des ? 'Total, à partir de' : 'Total'
      compter(vu, une); vu = une
      mois.hidden = !parMois; mois.textContent = parMois ? 'puis ' + (desM ? 'dès ' : '') + nb(parMois) + ' par mois' : ''
      if (barre) { barre.querySelector('[data-lib2]').textContent = lib.textContent; barre.querySelector('[data-tot2]').textContent = nb(une); barre.querySelector('[data-mois2]').textContent = mois.textContent; choisi = liste.children.length > 0; montre() }
    }
    // un vrai panier : quantités, lignes liées (le suivi vient avec le site, le cahier avec la brochure, la synthèse dès deux services)
    var par = {}; lignes.forEach(function (l) { par[l.dataset.id] = l })
    var on = function (l) { return l.querySelector('.tl-b').getAttribute('aria-pressed') === 'true' }
    var pose = function (l, v) {
      l.querySelector('.tl-b').setAttribute('aria-pressed', v ? 'true' : 'false'); if (!v) l._q = 1
      var q = l.querySelector('.tl-q'); if (q) { q.hidden = !v; q.querySelector('output').textContent = l._q || 1 }
    }
    var exige = function (l) { return (l.dataset.req || '').split('|').filter(Boolean) }
    var regles = function () {
      // une ligne qui en exige une autre s'éteint quand aucune des lignes exigées n'est retenue
      lignes.forEach(function (l) { var r = exige(l); if (r.length && on(l) && !r.some(function (k) { return on(par[k]) })) pose(l, false) })
      // la synthèse suit le nombre de services audités
      var a = par.aud, s = par.syn; if (a && s) pose(s, on(a) && (a._q || 1) >= 2)
      // le suivi suit le site ou l'outil : coché avec lui, décoché avec lui
      pose(par.sui, on(par.vit) || on(par.mes)); pose(par.suo, on(par.out))
    }
    var SUIT = { syn: 1, sui: 1, suo: 1 }
    lignes.forEach(function (l) {
      l._q = 1
      l.querySelector('.tl-b').addEventListener('click', function () {
        if (SUIT[l.dataset.id]) return
        var v = !on(l); pose(l, v)
        if (v) { var r = exige(l); if (r.length && !r.some(function (k) { return on(par[k]) })) pose(par[r[0]], true); if (l.dataset.add) pose(par[l.dataset.add], true) }
        regles(); majT()
      })
      var q = l.querySelector('.tl-q')
      if (q) q.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return
        l._q = Math.max(0, Math.min(+l.dataset.max || 99, (l._q || 1) + +b.dataset.d))
        if (!l._q) pose(l, false); else q.querySelector('output').textContent = l._q
        regles(); majT()
      })
    })
    // les exemples de l'en-tête composent le devis d'un appui, puis amènent la page dessus
    document.querySelectorAll('[data-ex]').forEach(function (b) {
      b.addEventListener('click', function () {
        lignes.forEach(function (l) { pose(l, false) })
        b.dataset.ex.split(' ').forEach(function (x) { var y = x.split(':'), l = par[y[0]]; if (!l) return; l._q = +y[1]; pose(l, true) })
        regles(); majT()
        var c = innerWidth > 860 ? tq.closest('section') : par[b.dataset.ex.split(':')[0]].closest('.tq-g'); c.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' })
      })
    })

  }
})()
