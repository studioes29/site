/* Cartes rares : la lumière vit toute seule (un trait de vernis traverse la carte, le reflet tourne), et suit la souris ou le doigt quand il y en a un. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const C = [...document.querySelectorAll('.rare')].map((el, i) => {
    const rf = document.createElement('i'); rf.className = 'reflet'; rf.setAttribute('aria-hidden', 'true'); el.appendChild(rf);
    return { el, vu: false, p: null, mx: 30, my: 20, ph: i * 1.7 };
  });
  if (!C.length || calme) return;
  const io = new IntersectionObserver(es => es.forEach(e => { const c = C.find(x => x.el === e.target); if (c) c.vu = e.isIntersecting; }), { rootMargin: '80px' });
  C.forEach(c => {
    io.observe(c.el);
    c.el.addEventListener('pointermove', e => { const r = c.el.getBoundingClientRect(); c.p = { x: Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)), y: Math.min(1, Math.max(0, (e.clientY - r.top) / r.height)) }; });
    c.el.addEventListener('pointerleave', () => { c.p = null; c.el.style.removeProperty('--tx'); c.el.style.removeProperty('--ty'); });
  });
  const doux = u => u * u * (3 - 2 * u);
  const pas = now => {
    const t = now / 1000;
    for (const c of C) {
      if (!c.vu) continue;
      const s = c.el.style, T = t + c.ph;
      let cx, cy, sx;
      if (c.p) { cx = c.p.x * 100; cy = c.p.y * 100; sx = -20 + c.p.x * 140; s.setProperty('--tx', ((.5 - c.p.y) * 7).toFixed(2) + 'deg'); s.setProperty('--ty', ((c.p.x - .5) * 9).toFixed(2) + 'deg'); }
      else { cx = 50 + 36 * Math.sin(T * .55); cy = 36 + 26 * Math.cos(T * .4); const u = (T % 6.5) / 6.5; sx = u < .42 ? -35 + doux(u / .42) * 200 : 170; }
      c.mx += (cx - c.mx) * .09; c.my += (cy - c.my) * .09;
      s.setProperty('--mx', c.mx.toFixed(1) + '%'); s.setProperty('--my', c.my.toFixed(1) + '%');
      s.setProperty('--bx', (20 + c.mx * .6).toFixed(1) + '%'); s.setProperty('--by', (20 + c.my * .6).toFixed(1) + '%');
      s.setProperty('--sx', sx.toFixed(1) + '%'); s.setProperty('--ang', ((T * 40) % 360).toFixed(1) + 'deg');
    }
    requestAnimationFrame(pas);
  };
  requestAnimationFrame(pas);
})();
