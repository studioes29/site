(() => {
  const s = document.querySelector('#jour'); if (!s) return;
  const L = [...document.querySelectorAll('#pile li')], r = document.querySelector('#heure'), m = document.querySelector('#moment'), a = document.querySelector('#aide'), NUIT = 6, calme = matchMedia('(prefers-reduced-motion:reduce)').matches;
  let n = 0, main = false, h = [];
  const va = k => {
    n = Math.max(0, Math.min(L.length - 1, k)); L.forEach((li, i) => { li.classList.toggle('off', i > n); li.classList.toggle('vue', i === n); li.setAttribute('aria-hidden', i !== n); });
    s.classList.toggle('nuit', n >= NUIT); document.querySelector('.top#hd').classList.toggle('clair', n < NUIT); s.style.setProperty('--k', n / (L.length - 1));
    const t = L[n].querySelector('.fe-l').dataset.m; m.textContent = t; r.value = n; r.setAttribute('aria-valuetext', t);
  };
  const prend = () => { if (main) return; main = true; h.forEach(clearTimeout); a.style.visibility = 'hidden'; };
  r.addEventListener('input', () => { prend(); va(+r.value); });
  /* on peut aussi balayer ou toucher la pile */
  const p = document.querySelector('#pile'); let x = null, y = 0;
  p.addEventListener('pointerdown', e => { x = e.clientX; y = e.clientY; });
  p.addEventListener('pointerup', e => { if (x === null) return; const d = e.clientX - x; if (Math.abs(e.clientY - y) < 40) { prend(); va(n + (d > 30 ? -1 : 1)); } x = null; });
  p.style.touchAction = 'pan-y'; p.addEventListener('dragstart', e => e.preventDefault());
  va(0);
  /* les trois premiers tirages se posent seuls, pour montrer le geste */
  if (!calme) h = [1, 2].map(k => setTimeout(() => { if (!main) va(k); }, 1100 + k * 1300));
  const v = document.querySelector('#livraison');
  v.querySelectorAll('.fe-s button').forEach(b => b.addEventListener('click', () => { v.dataset.v = b.dataset.v; v.querySelectorAll('.fe-s button').forEach(c => c.setAttribute('aria-pressed', c === b)); v.querySelectorAll('[data-p]').forEach(c => { c.hidden = c.dataset.p !== b.dataset.v; }); }));
  new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { v.classList.add('vu'); o.disconnect(); } }, { threshold: .1 }).observe(v.querySelector('.fe-pl'));
})();
