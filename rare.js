/* Cartes rares : la carte oscille doucement, comme tenue en main sous une lampe, et le reflet glisse dessus selon son inclinaison.
   À la souris ou au doigt, c'est le pointeur qui incline la carte. Les cartes ajoutées plus tard (rangées redessinées) sont prises en compte. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const v = /[?&]rare=(\w+)/.exec(location.search); if (v) document.documentElement.dataset.rare = v[1];  // essai : ?rare=or
  const C = new Map(); let n = 0;
  const io = calme ? null : new IntersectionObserver(es => es.forEach(e => { const c = C.get(e.target); if (c) c.vu = e.isIntersecting; }), { rootMargin: '80px' });
  const prends = el => {
    if (C.has(el)) return;
    const rf = document.createElement('i'); rf.className = 'reflet'; rf.setAttribute('aria-hidden', 'true'); el.appendChild(rf);
    const c = { vu: false, p: null, a: 0, b: 0, ph: (n++) * 1.9 }; C.set(el, c); if (calme) return;
    io.observe(el);
    el.addEventListener('pointermove', e => { const r = el.getBoundingClientRect(); c.p = { x: Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)), y: Math.min(1, Math.max(0, (e.clientY - r.top) / r.height)) }; });
    el.addEventListener('pointerleave', () => { c.p = null; });
  };
  const cherche = () => { document.querySelectorAll('.rare').forEach(prends); C.forEach((c, el) => { if (!el.isConnected) { C.delete(el); if (io) io.unobserve(el); } }); };
  cherche(); new MutationObserver(cherche).observe(document.body, { childList: true, subtree: true });
  if (calme) return;
  const pas = now => {
    const t = now / 1000;
    C.forEach((c, el) => {
      if (!c.vu) return;
      const T = t + c.ph, s = el.style;
      // inclinaison visée, de -1 à 1 sur chaque axe : le pointeur, sinon une dérive organique (plusieurs rythmes superposés, avec des temps de repos)
      const rep = .5 + .5 * Math.sin(T * .23), vie = rep * rep * (3 - 2 * rep);
      const ca = c.p ? (c.p.x - .5) * 2 : (Math.sin(T * .41) * .55 + Math.sin(T * .97 + 1.3) * .3 + Math.sin(T * 2.1 + .4) * .09) * (.35 + .65 * vie);
      const cb = c.p ? (c.p.y - .5) * 2 : (Math.cos(T * .33 + .8) * .5 + Math.sin(T * .71) * .3 + Math.cos(T * 1.9) * .08) * (.35 + .65 * vie);
      c.a += (ca - c.a) * .05; c.b += (cb - c.b) * .05;
      s.setProperty('--dir', (108 + c.b * 16).toFixed(1) + 'deg');
      s.setProperty('--ty', (c.a * (c.p ? 7 : 4.5)).toFixed(2) + 'deg'); s.setProperty('--tx', (-c.b * (c.p ? 6 : 3)).toFixed(2) + 'deg');
      s.setProperty('--sx', (50 + c.a * 78).toFixed(1) + '%');
      s.setProperty('--mx', (50 + c.a * 44).toFixed(1) + '%'); s.setProperty('--my', (38 + c.b * 34).toFixed(1) + '%');
      s.setProperty('--bx', (50 + c.a * 46).toFixed(1) + '%'); s.setProperty('--by', (50 + c.b * 40).toFixed(1) + '%');
      s.setProperty('--ang', ((T * 36) % 360).toFixed(1) + 'deg');
    });
    requestAnimationFrame(pas);
  };
  requestAnimationFrame(pas);
})();
