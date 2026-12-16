/* Modules d'offre : la saison (page Culture) et l'audit. Les prix sont ceux affichés sur la page.
   Le nombre se choisit sur une grille de cases : on clique ou on glisse jusqu'à la case voulue. Un curseur caché garde le clavier et les lecteurs d'écran. */
(function () {
  var nb = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €' }
  document.querySelectorAll('[data-cz]').forEach(function (z) {
    var r = z.querySelector('.cz-r'), g = z.querySelector('.cz-g'), c = [].slice.call(g.children), mn = +r.min, tenu = false, depart = 0
    var peindre = function () {
      var v = +r.value
      c.forEach(function (e, k) { e.classList.toggle('on', k < v) })
      document.querySelectorAll('[data-v="' + r.id + '"]').forEach(function (e) { e.textContent = v })
      document.querySelectorAll('[data-pl="' + r.id + '"]').forEach(function (e) { e.hidden = v < 2 })
    }
    var poser = function (v) { v = Math.max(mn, Math.min(+r.max, v)); if (v !== +r.value) { r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })) } }
    var rang = function (e) { var t = document.elementFromPoint(e.clientX, e.clientY); var k = c.indexOf(t); return k }
    g.addEventListener('pointerdown', function (e) {
      var k = rang(e); if (k < 0) return
      tenu = true; depart = +r.value
      // recliquer la dernière case allumée l'éteint, pour pouvoir revenir en arrière d'un cran
      poser(k + 1 === depart ? k : k + 1)
      c[k].classList.add('dn'); setTimeout(function () { c[k].classList.remove('dn') }, 180)
    })
    window.addEventListener('pointermove', function (e) { if (!tenu || e.pointerType === 'touch') return; var k = rang(e); if (k >= 0) poser(k + 1) })
    window.addEventListener('pointerup', function () { tenu = false }); window.addEventListener('pointercancel', function () { tenu = false })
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
})()
