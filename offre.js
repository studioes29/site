/* Modules d'offre : la saison (page Culture) et l'audit. Les prix sont ceux affichés sur la page. */
(function () {
  var nb = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €' }
  var borne = function (i) { var v = parseInt(i.value, 10); if (isNaN(v)) v = +i.min; v = Math.max(+i.min, Math.min(+i.max, v)); i.value = v; return v }
  var pas = function (racine, maj) {
    racine.querySelectorAll('.st').forEach(function (s) {
      var i = s.querySelector('input')
      s.querySelector('[data-m]').addEventListener('click', function () { i.value = (parseInt(i.value, 10) || 0) - 1; maj() })
      s.querySelector('[data-p]').addEventListener('click', function () { i.value = (parseInt(i.value, 10) || 0) + 1; maj() })
      i.addEventListener('change', maj); i.addEventListener('input', function () { if (i.value !== '') maj() })
    })
  }
  var sz = document.querySelector('[data-sz]')
  if (sz) {
    var n = sz.querySelector('#sz-n'), p = sz.querySelector('#sz-p'), bro = sz.querySelector('[data-b=bro]'), dec = sz.querySelector('[data-b=dec]')
    var px = function (k) { return sz.querySelector('[data-px=' + k + ']') }
    var maj = function (e) {
      // au moins un bloc reste coché : décocher le dernier recoche l'autre
      if (!bro.checked && !dec.checked) { (e && e.target === bro ? dec : bro).checked = true }
      var ev = borne(n), so = borne(p)
      var d = 1490 + Math.max(0, ev - 10) * 75, ph = so * 350
      px('dec').textContent = nb(d); px('ph').textContent = nb(ph)
      sz.querySelector('[data-tot]').textContent = nb((bro.checked ? 1490 : 0) + (dec.checked ? d : 0) + ph)
    }
    bro.addEventListener('change', maj); dec.addEventListener('change', maj); pas(sz, maj); maj()
  }
  var au = document.querySelector('[data-au]')
  if (au) {
    var s = au.querySelector('#au-n'), syn = au.querySelector('[data-syn]')
    var majA = function () {
      var v = borne(s), y = v >= 2 ? 450 : 0
      au.querySelector('[data-px=sv]').textContent = nb(v * 450); au.querySelector('[data-px=sy]').textContent = nb(y)
      syn.style.opacity = y ? '' : '.5'
      au.querySelector('[data-tot]').textContent = nb(v * 450 + y)
    }
    pas(au, majA); majA()
  }
})()
