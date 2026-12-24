(() => {
  const s = document.querySelector('#jour'); if (!s) return;
  const P = [...s.querySelectorAll('#photos li')], B = [...s.querySelectorAll('#moments button')], mom = s.querySelector('#mom'), lieu = s.querySelector('#lieu'), bt = s.querySelector('#pause'), ph = s.querySelector('#photos'), hd = document.querySelector('#hd');
  const calme = matchMedia('(prefers-reduced-motion:reduce)').matches, NUIT = 5, PAS = 2800;
  let n = 0, t = 0, joue = !calme, vu = true, a1 = null;
  const va = (k, vite) => {
    k = (k + P.length) % P.length; if (k === n) return; const d = k > n ? 1 : -1, av = P[n], on = P[k];
    if (a1) a1.finish(); P.forEach(x => x.classList.remove('on', 'av')); av.classList.add('av'); on.classList.add('on');
    if (!calme) { const o = { duration: vite ? 300 : 800, easing: 'cubic-bezier(.7,0,.2,1)' };
      a1 = on.animate([{ clipPath: d > 0 ? 'inset(0 0 0 100%)' : 'inset(0 100% 0 0)' }, { clipPath: 'inset(0)' }], o);
      on.firstElementChild.animate([{ transform: `translateX(${d * 14}%) scale(1.04)` }, { transform: 'none' }], o); av.firstElementChild.animate([{ transform: 'none' }, { transform: `translateX(${-d * 9}%)` }], o); }
    n = k; B.forEach((b, i) => { b.toggleAttribute('aria-current', i === n); if (i === n) b.setAttribute('aria-current', 'true'); b.classList.toggle('fait', i < n); });
    mom.textContent = B[n].textContent; lieu.textContent = on.dataset.f; const nu = n >= NUIT; s.classList.toggle('nuit', nu); if (hd) hd.classList.toggle('clair', !nu);
  };
  const tour = () => { clearTimeout(t); if (joue && vu) t = setTimeout(() => { va(n + 1); tour(); }, PAS); };
  const etat = v => { joue = v; s.classList.toggle('fixe', !v); bt.setAttribute('aria-label', v ? 'Mettre en pause' : 'Faire défiler la journée'); tour(); };
  bt.addEventListener('click', () => etat(!joue));
  B.forEach((b, i) => { b.addEventListener('click', () => { etat(false); va(i); }); });
  /* le doigt ou la souris traverse la photo : la journée passe avec lui */
  let x0 = null, n0 = 0;
  ph.addEventListener('pointerdown', e => { x0 = e.clientX; n0 = n; });
  ph.addEventListener('pointermove', e => {
    if (e.pointerType === 'mouse') { const r = ph.getBoundingClientRect(), k = Math.min(P.length - 1, Math.floor((e.clientX - r.left) / r.width * P.length)); if (k !== n) { if (joue) etat(false); va(k, true); } return; }
    if (x0 === null) return; const d = x0 - e.clientX, k = Math.max(0, Math.min(P.length - 1, n0 + Math.round(d / (ph.clientWidth / 5)))); if (k !== n) { if (joue) etat(false); va(k, true); }
  });
  ['pointerup', 'pointercancel'].forEach(v => ph.addEventListener(v, () => { x0 = null; }));
  new IntersectionObserver(e => { vu = e[0].isIntersecting; tour(); }, { threshold: .3 }).observe(s);
  etat(joue);
})();
