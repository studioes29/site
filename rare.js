/* Cartes rares : la carte oscille doucement, comme tenue en main sous une lampe, et le reflet glisse dessus selon son inclinaison.
   À la souris, c'est le pointeur qui incline la carte. Sur mobile, le doigt posé sur la carte la fait pivoter (même pendant le défilement),
   le défilement de la page déplace la lumière, et l'inclinaison du téléphone aussi quand le navigateur la donne sans autorisation.
   Les cartes ajoutées plus tard (rangées redessinées) sont prises en compte. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const C = new Map(); let n = 0;
  const io = calme ? null : new IntersectionObserver(es => es.forEach(e => { const c = C.get(e.target); if (c) c.vu = e.isIntersecting; }), { rootMargin: '80px' });
  const pos = (el, x, y) => { const r = el.getBoundingClientRect(); return { x: Math.min(1, Math.max(0, (x - r.left) / r.width)), y: Math.min(1, Math.max(0, (y - r.top) / r.height)) }; };
  const prends = el => {
    if (C.has(el)) return;
    const rf = document.createElement('i'); rf.className = 'reflet'; rf.setAttribute('aria-hidden', 'true'); el.appendChild(rf);
    const c = { vu: false, p: null, doigt: 0, a: 0, b: 0, ph: (n++) * 1.9 }; C.set(el, c); if (calme) return;
    io.observe(el);
    el.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') c.p = pos(el, e.clientX, e.clientY); });
    el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') c.p = null; });
    // au doigt : événements tactiles passifs, ils continuent d'arriver pendant que la page ou la rangée défile
    const tient = e => { const t = e.touches[0]; if (t) { c.p = pos(el, t.clientX, t.clientY); c.doigt = 1; } };
    el.addEventListener('touchstart', tient, { passive: true }); el.addEventListener('touchmove', tient, { passive: true });
    const lache = () => { c.doigt = 0; setTimeout(() => { if (!c.doigt) c.p = null; }, 350); };
    el.addEventListener('touchend', lache, { passive: true }); el.addEventListener('touchcancel', lache, { passive: true });
  };
  const cherche = () => { document.querySelectorAll('.rare').forEach(prends); C.forEach((c, el) => { if (!el.isConnected) { C.delete(el); if (io) io.unobserve(el); } }); };
  cherche(); new MutationObserver(cherche).observe(document.body, { childList: true, subtree: true });
  if (calme) return;
  // inclinaison du téléphone (Android et autres navigateurs qui la donnent sans demander) : écart par rapport à la tenue de départ
  let G = null, g0 = null;
  const ecoute = () => addEventListener('deviceorientation', e => { if (e.gamma == null) return; if (!g0) g0 = { a: e.gamma, b: e.beta }; g0.a += (e.gamma - g0.a) * .004; g0.b += (e.beta - g0.b) * .004;
      G = { a: Math.max(-1, Math.min(1, (e.gamma - g0.a) / 18)), b: Math.max(-1, Math.min(1, (e.beta - g0.b) / 18)) }; });
  if ('DeviceOrientationEvent' in window) {
    if (typeof DeviceOrientationEvent.requestPermission !== 'function') ecoute();
    else if (C.size) {
      // iPhone : Safari exige l'accord du visiteur, demandé au premier toucher de la page (une fois par visite ; un refus n'est pas redemandé)
      let st = ''; try { st = sessionStorage.getItem('rare-gyro') || ''; } catch (e) {}
      if (st !== 'non') {
        const demande = () => { removeEventListener('click', demande, true);
          DeviceOrientationEvent.requestPermission().then(r => { try { sessionStorage.setItem('rare-gyro', r === 'granted' ? 'ok' : 'non'); } catch (e) {} if (r === 'granted') ecoute(); }).catch(() => {}); };
        addEventListener('click', demande, true);
      }
    }
  }
  const tactile = matchMedia('(hover: none)').matches;
  const pas = now => {
    const t = now / 1000, H = innerHeight, W = innerWidth;
    C.forEach((c, el) => {
      if (!c.vu) return;
      const T = t + c.ph, s = el.style;
      // inclinaison visée, de -1 à 1 sur chaque axe : le pointeur, sinon une dérive organique (plusieurs rythmes superposés, avec des temps de repos)
      const rep = .5 + .5 * Math.sin(T * .23), vie = rep * rep * (3 - 2 * rep);
      let ca = (Math.sin(T * .41) * .55 + Math.sin(T * .97 + 1.3) * .3 + Math.sin(T * 2.1 + .4) * .09) * (.35 + .65 * vie);
      let cb = (Math.cos(T * .33 + .8) * .5 + Math.sin(T * .71) * .3 + Math.cos(T * 1.9) * .08) * (.35 + .65 * vie);
      if (tactile) {  // sur mobile, la place de la carte à l'écran pèse : faire défiler la page ou la rangée déplace la lumière
        const r = el.getBoundingClientRect(), py = ((r.top + r.height / 2) / H - .5) * 2, px = ((r.left + r.width / 2) / W - .5) * 2;
        ca = ca * .45 + px * .7; cb = cb * .45 - py * .85;
        if (G) { ca = ca * .5 + G.a; cb = cb * .5 + G.b; }
      }
      if (c.p) { ca = (c.p.x - .5) * 2; cb = (c.p.y - .5) * 2; }
      ca = Math.max(-1.2, Math.min(1.2, ca)); cb = Math.max(-1.2, Math.min(1.2, cb));
      const k = c.p ? .14 : .06; c.a += (ca - c.a) * k; c.b += (cb - c.b) * k;
      const fort = c.p ? 1.5 : 1;
      s.setProperty('--dir', (108 + c.b * 16).toFixed(1) + 'deg');
      s.setProperty('--ty', (c.a * 4.5 * fort).toFixed(2) + 'deg'); s.setProperty('--tx', (-c.b * 3.2 * fort).toFixed(2) + 'deg');
      s.setProperty('--sx', (50 + c.a * 78).toFixed(1) + '%');
      s.setProperty('--mx', (50 + c.a * 44).toFixed(1) + '%'); s.setProperty('--my', (38 + c.b * 34).toFixed(1) + '%');
      s.setProperty('--bx', (50 + c.a * 46).toFixed(1) + '%'); s.setProperty('--by', (50 + c.b * 40).toFixed(1) + '%');
      s.setProperty('--ang', ((T * 36) % 360).toFixed(1) + 'deg');
    });
    requestAnimationFrame(pas);
  };
  requestAnimationFrame(pas);
})();
