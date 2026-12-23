/* Studio ES 2027 : interactions du site */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduit = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tactile = matchMedia('(hover: none)').matches;
  const NB = ' ', fmt = n => { const [e, d] = (Math.round(n * 100) / 100).toFixed(2).split('.'); return e.replace(/\B(?=(\d{3})+(?!\d))/g, NB) + (d === '00' ? '' : ',' + d); };
  const compte = (p, t) => { try { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: p, title: t || p, event: true }); } catch (e) {} };
  const toast = t => { const e = $('#toast'); if (!e) return; e.textContent = t; e.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(() => e.classList.remove('on'), 3400); };
  const ico = id => `<svg class="i"><use href="#${id}"/></svg>`;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const rangs = el => [...el.children].forEach((c, i) => c.style.setProperty('--i', i));

  /* une nouvelle page s'ouvre toujours en haut, sauf si son adresse vise une rubrique précise */
  try { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; } catch (e) {}
  const nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
  if (!location.hash && (!nav || nav.type !== 'back_forward')) scrollTo(0, 0);
  /* au retour (bouton précédent, croix d'une étude de cas), la page reprend là où le visiteur l'avait quittée */
  try {
    addEventListener('pagehide', () => sessionStorage.setItem('y:' + location.pathname, scrollY));
    if (nav && nav.type === 'back_forward') { const y = +sessionStorage.getItem('y:' + location.pathname) || 0;
      if (y) { const va = () => scrollTo(0, y); va(); addEventListener('load', () => { va(); setTimeout(va, 120); }); } }
  } catch (e) {}
  /* bouton retour : la page précédente du site si elle existe, sinon l'accueil ; caché sur l'accueil */
  const ret = document.querySelector('[data-ret]');
  if (ret) { if (document.getElementById('hx')) ret.hidden = true;
    ret.addEventListener('click', e => { try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch (x) {} }); }
  /* en-tête, dock et retour en haut : verre dépoli, version nuit au-dessus des rubriques sombres */
  const hd = $('#hd'), dock = $('#dock'), hautBt = $('.haut-bt'), sombres = $$('[data-dark]'), feuilles = $$('.feuille');
  /* empilement : chaque rubrique se fige à sa fin, la suivante glisse par-dessus (sauf .libre : rubrique dont la hauteur change en cours d'usage, comme celle du module d'aperçu) */
  const pile = [...document.querySelectorAll('main > .hero, main > .hv, main > .mh, main > .feuille:not(.libre)')];
  /* la hauteur de chaque rubrique est mesurée seulement quand elle change vraiment, le haut de figeage est calculé en CSS sur la petite hauteur d'écran : rien ne saute quand la barre du navigateur mobile apparaît */
  const fige = () => pile.forEach(el => { el.classList.add('empile'); const h = el.offsetHeight; if (Math.abs((el._h || 0) - h) > 2) { el._h = h; el.style.setProperty('--h', h + 'px'); } });
  fige(); if (window.ResizeObserver) { const ro = new ResizeObserver(() => fige()); pile.forEach(el => ro.observe(el)); }
  /* la rubrique visible à une hauteur donnée est la dernière feuille qui la recouvre */
  /* sur les pages en deux teintes, les feuilles sont dans un conteneur : elles comptent aussi pour la teinte du menu */
  const zones = pile.concat([...document.querySelectorAll('main > .ag > .mh, main > .ag > .feuille')]);
  const ici = y => { let h = null; for (const el of zones) { const r = el.getBoundingClientRect(); if (r.top <= y && r.bottom > y) h = el; } return h; };
  const sur = y => { const h = ici(y); return !!h && h.hasAttribute('data-dark'); };
  const teinte = (el, y) => { const h = ici(y); const f = h ? getComputedStyle(h).getPropertyValue('--fond').trim() : ''; if (f !== el._f) { el._f = f; el.style.setProperty('--hf', f || 'var(--papier)'); } };
  let tic = false;
  const etat = () => {
    tic = false; const y = scrollY, H = innerHeight;
    hd.classList.toggle('on', y > 10); hd.classList.toggle('dk', sur(32)); teinte(hd, 32);
    const loin = y > H * 1.2;
    if (dock) { dock.classList.toggle('dk', sur(innerWidth > 860 ? 40 : H - 40)); dock.classList.toggle('haut', loin); }
    if (hautBt) { hautBt.classList.toggle('on', loin); hautBt.classList.toggle('dk', sur(H - 50)); }
    pile.forEach((el, i) => { const n = pile[i + 1]; if (!n) return; const d = clamp((H * .3 - n.getBoundingClientRect().top) / (H * .3), 0, 1); el.style.setProperty('--dim', reduit ? 0 : (d * d * .34).toFixed(3)); });
  };
  addEventListener('scroll', () => { if (!tic) { tic = true; requestAnimationFrame(etat); } }, { passive: true });
  addEventListener('resize', etat); etat();
  $$('[data-haut]').forEach(b => b.addEventListener('click', () => scrollTo({ top: 0, behavior: reduit ? 'auto' : 'smooth' })));

  /* réalisations web et outils : la fonction survolée, ciblée au clavier ou touchée met l'image du projet à jour */
  $$('[data-pz]').forEach(z => {
    const img = z.querySelector('.pz-v img'), bs = [...z.querySelectorAll('.pz-f button')];
    const va = b => { if (b.getAttribute('aria-pressed') === 'true') return; bs.forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
      const n = new Image(); n.onload = () => { img.classList.add('ch'); setTimeout(() => { img.removeAttribute('srcset'); img.removeAttribute('sizes'); img.src = b.dataset.im; img.classList.remove('ch'); }, reduit ? 0 : 160); }; n.src = b.dataset.im; };
    /* le survol est écouté sur la liste entière (et au premier mouvement), pour réagir même si le pointeur était déjà dessus */
    const sous = e => { const b = e.target.closest && e.target.closest('button'); if (b && bs.includes(b)) va(b); };
    const liste = z.querySelector('.pz-f'); ['mouseover', 'mousemove', 'pointerover', 'focusin', 'click'].forEach(t => liste.addEventListener(t, sous));
  });

  /* apparition au défilement */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -6% 0px', threshold: .06 });
  $$('.rv').forEach(e => io.observe(e));

  /* prix : chaque chiffre est une bande qui tourne, les chiffres s'arrêtent l'un après l'autre avec un léger rebond */
  const HC = 1.08, BANDE = '0123456789'.repeat(3).split('').map(d => `<span class="c">${d}</span>`).join('');
  const odo = (el, txt, depuisZero) => {
    if (!/\d/.test(txt)) { el.innerHTML = `<span class="sr">${txt}</span><span class="v" aria-hidden="true">${txt}</span>`; el._ch = null; if (!reduit) el.animate([{ opacity: 0, transform: 'translateY(.2em)' }, { opacity: 1, transform: 'none' }], { duration: 450, easing: 'ease-out' }); return; }
    const ch = [...txt].filter(c => /\d/.test(c)).map(Number), anc = depuisZero ? [] : (el._ch || []);
    el.innerHTML = `<span class="sr">${txt}</span>` + '<span class="od" aria-hidden="true">' + [...txt].map(c => /\d/.test(c) ? `<span class="dg"><b>${c}</b><span>${BANDE}</span></span>` : c === ',' ? '<span class="vg">,</span>' : '<span class="sp"></span>').join('') + '</span>';
    const cols = $$('.dg>span', el), n = cols.length; let fin = 0;
    cols.forEach((c, i) => {
      const d = ch[i], p = anc[anc.length - n + i];
      if (reduit || (p === d && anc.length === n)) { c.style.transform = `translateY(${-d * HC}em)`; return; }
      const dep = p == null ? 0 : p, arr = 20 + d, dur = 650 + i * 150; fin = Math.max(fin, dur);
      c.animate([{ transform: `translateY(${-dep * HC}em)`, filter: 'blur(0)' }, { filter: 'blur(1.4px)', offset: .5 }, { transform: `translateY(${-arr * HC}em)`, filter: 'blur(0)' }], { duration: dur, easing: 'cubic-bezier(.22,.8,.26,1.14)', fill: 'forwards' });
    });
    if (fin && !reduit) el.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.07)' }, { transform: 'scale(1)' }], { duration: 360, delay: fin - 140, easing: 'ease-out' });
    el._ch = ch;
  };
  const prix = (el, v) => {
    if (!el) return; const txt = v == null ? 'Sur devis' : fmt(v);
    el.classList.toggle('txt', v == null); const px = el.closest('.px'); if (px) px.classList.toggle('sd', v == null);
    if (el.dataset.t === txt) return; el.dataset.t = txt; el.dataset.v = v == null ? '' : v;
    const sr = el.querySelector('.sr'); if (sr) sr.textContent = txt;
    if (el.dataset.vu) odo(el, txt, false);
  };
  /* première apparition : les chiffres tournent depuis zéro quand la carte entre à l'écran */
  const prixVus = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { const el = e.target; prixVus.unobserve(el); el.dataset.vu = 1; odo(el, el.dataset.t, true); } }), { threshold: .6 });
  $$('.prix').forEach(el => { const tx = el.textContent.trim(); el.dataset.t = /\d/.test(tx) ? tx.replace(/\s/g, NB) : tx.replace(/\s/g, '\u00a0'); el.innerHTML = `<span class="sr">${el.dataset.t}</span><span class="v" aria-hidden="true" style="visibility:hidden">${el.dataset.t}</span>`; if (reduit) { el.dataset.vu = 1; odo(el, el.dataset.t, true); } else prixVus.observe(el); });

  /* cartes d'accueil : inclinaison légère au pointeur */
  if (!tactile && !reduit) $$('[data-tilt]').forEach(c => {
    c.addEventListener('pointermove', ev => { const r = c.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height; c.style.setProperty('--ry', ((x - .5) * 3).toFixed(2) + 'deg'); c.style.setProperty('--rx', ((.5 - y) * 3).toFixed(2) + 'deg'); });
    c.addEventListener('pointerleave', () => ['--rx', '--ry'].forEach(p => c.style.removeProperty(p)));
  });

  /* bannière : le viseur fait la mise au point, déclenche, puis la photo se range dans la page d'accueil d'un site ; les étiquettes suivent */
  const charge = i => { if (!i) return; if (i.dataset.srcset) { i.srcset = i.dataset.srcset; i.removeAttribute('data-srcset'); } if (i.dataset.src) { i.src = i.dataset.src; i.removeAttribute('data-src'); } };
  const puces = $$('[data-chips]').map(el => ({ ims: $$('.win > img', el), k: 0 }));
  const avancePuces = () => puces.forEach(D => { if (!D.ims.length) return; D.ims[D.k].classList.remove('on'); D.k = (D.k + 1) % D.ims.length; charge(D.ims[D.k]); D.ims[D.k].classList.add('on'); });
  const ban = $('#ban');
  if (ban) {
    const ims = $$('.shot .ph img', ban), hT = $('#banH');
    let k = 0, n = 1, vis = true, tm = [];
    /* cadrage dans la fenêtre du site : chaque photo est réduite et recentrée sur son sujet (data-f), sans laisser de vide */
    const ui = $('.shot .ui', ban), bar = $('.shot .bar', ban);
    const cadre = () => {
      const W = ban.clientWidth, H = ban.clientHeight; if (!W || !ui) return;
      const bh = bar ? bar.offsetHeight : 0;
      const L = ui.offsetLeft, T = ui.offsetTop + bh, R = L + ui.offsetWidth, B = ui.offsetTop + ui.offsetHeight;
      const cx = (L + R) / 2, cy = (T + B) / 2;
      ims.forEach(im => {
        const nw = im.naturalWidth, nh = im.naturalHeight; if (!nw || nw < 4) return;
        const f = (im.dataset.f || '.5 .45').split(' ').map(Number), q = Math.max(W / nw, H / nh);
        const fx = (W - nw * q) / 2 + f[0] * nw * q, fy = (H - nh * q) / 2 + f[1] * nh * q;
        let s = Math.max((cx - L) / fx, (R - cx) / (W - fx), (cy - T) / fy, (B - cy) / (H - fy), .2);
        s = Math.min(s, 1);
        /* le sujet arrive au centre de la fenêtre ; bords recalés pour qu'aucun vide n'apparaisse */
        let gx = cx - s * fx, gy = cy - s * fy;
        gx = Math.min(L, Math.max(R - s * W, gx)); gy = Math.min(T, Math.max(B - s * H, gy));
        const tx = gx - W / 2 + s * W / 2, ty = gy - H / 2 + s * H / 2;
        im.style.setProperty('--tx', tx.toFixed(1) + 'px'); im.style.setProperty('--ty', ty.toFixed(1) + 'px'); im.style.setProperty('--s', s.toFixed(4));
      });
    };
    ims.forEach(im => im.addEventListener('load', cadre));
    addEventListener('resize', () => { clearTimeout(cadre.t); cadre.t = setTimeout(cadre, 150); });
    cadre();
    /* chaque photo est chargée juste avant son tour, pas toutes au démarrage */
    setTimeout(() => charge(ims[1]), 2500);
    const plus = (f, ms) => tm.push(setTimeout(f, ms));
    const tour = premier => {
      tm.forEach(clearTimeout); tm = [];
      if (!vis || document.hidden) { plus(() => tour(premier), 800); return; }
      const im = ims[k];
      if (!premier) { ims.forEach(x => x.classList.toggle('on', x === im)); charge(im); avancePuces(); }
      plus(() => charge(ims[(k + 1) % ims.length]), 2500);
      ban.classList.remove('site', 'net', 'clic'); ban.classList.add('flou');
      hT.textContent = im.dataset.h;
      plus(() => { ban.classList.remove('flou'); ban.classList.add('net'); }, premier ? 900 : 700);
      plus(() => { ban.classList.remove('net', 'clic'); ban.classList.add('site'); }, premier ? 2150 : 1900);
      plus(() => { ban.classList.remove('site'); }, premier ? 6300 : 6050);
      plus(() => { k = (k + 1) % ims.length; tour(false); }, premier ? 7250 : 7000);
    };
    if (!reduit) {
      new IntersectionObserver(e => { vis = e[0].isIntersecting; }, { threshold: .15 }).observe(ban);
      tour(true);
    }
  }


  /* menu mobile */
  const brg = $('[data-mnu]'), mnu = $('#mnu');
  if (brg && mnu) {
    const ferme = () => { brg.setAttribute('aria-expanded', 'false'); brg.setAttribute('aria-label', 'Ouvrir le menu'); mnu.classList.remove('on'); setTimeout(() => { if (!mnu.classList.contains('on')) { mnu.hidden = true; document.documentElement.classList.remove('mnu-on'); document.documentElement.style.overflow = ''; } }, 650); };
    brg.addEventListener('click', () => {
      if (mnu.classList.contains('on')) return ferme();
      const r = brg.getBoundingClientRect(); mnu.style.setProperty('--ox', (r.left + r.width / 2) + 'px'); mnu.style.setProperty('--oy', (r.top + r.height / 2) + 'px');
      mnu.hidden = false; brg.setAttribute('aria-expanded', 'true'); brg.setAttribute('aria-label', 'Fermer le menu'); document.documentElement.classList.add('mnu-on'); document.documentElement.style.overflow = 'hidden';
      requestAnimationFrame(() => requestAnimationFrame(() => mnu.classList.add('on')));
    });
    $$('a, [data-est]', mnu).forEach(a => a.addEventListener('click', ferme));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && mnu.classList.contains('on')) ferme(); });
  }
  /* dock : la lentille se pose sur la rubrique en cours ; on peut la faire glisser d'une rubrique à l'autre */
  if (dock) {
    const lens = $('.lens', dock), liens = $$('a', dock);
    const pose = (a, dx, w) => { if (!lens || (!a && dx == null)) return; dock.style.setProperty('--lx', (dx != null ? dx : a.offsetLeft) + 'px'); dock.style.setProperty('--lw', (w || (a ? a.offsetWidth : 56)) + 'px'); dock.classList.add('a-lens'); };
    const ici = liens.find(a => a.getAttribute('aria-current') === 'page');
    if (ici) requestAnimationFrame(() => pose(ici));
    let x0 = null, glisse = false, vise = null, bloque = false;
    const sous = x => { const r0 = dock.getBoundingClientRect(); const c = x - r0.left; let m = null, d = 1e9; liens.forEach(a => { const k = Math.abs(a.offsetLeft + a.offsetWidth / 2 - c); if (k < d) { d = k; m = a; } }); return m; };
    dock.addEventListener('dragstart', e => e.preventDefault()); dock.addEventListener('contextmenu', e => e.preventDefault());
    dock.addEventListener('pointerdown', e => { if (!e.target.closest('a')) return; x0 = e.clientX; glisse = false; });
    dock.addEventListener('pointermove', e => {
      if (x0 == null) return;
      if (!glisse && Math.abs(e.clientX - x0) > 6) { glisse = true; dock.classList.add('glisse'); try { dock.setPointerCapture(e.pointerId); } catch (x) {} }
      if (!glisse) return;
      const r0 = dock.getBoundingClientRect(), c = e.clientX - r0.left, a = sous(e.clientX), w = a.offsetWidth, mn = liens[0].offsetLeft, dern = liens[liens.length - 1], mx = dern.offsetLeft + dern.offsetWidth - w;
      pose(null, Math.max(mn, Math.min(mx, c - w / 2)), w);
      if (a !== vise) { liens.forEach(l => l.classList.toggle('sur', l === a)); vise = a; if (navigator.vibrate) try { navigator.vibrate(3); } catch (x) {} }
    });
    const fin = () => {
      if (x0 == null) return; x0 = null;
      if (!glisse) return;
      dock.classList.remove('glisse'); bloque = true; setTimeout(() => bloque = false, 400);
      if (vise) { pose(vise); const h = vise.href; if (vise !== ici) setTimeout(() => location.href = h, 120); else liens.forEach(l => l.classList.remove('sur')); }
      glisse = false;
    };
    dock.addEventListener('pointerup', fin); dock.addEventListener('pointercancel', () => { x0 = null; glisse = false; dock.classList.remove('glisse'); if (ici) pose(ici); else dock.classList.remove('a-lens'); liens.forEach(l => l.classList.remove('sur')); });
    dock.addEventListener('click', e => { if (bloque) { e.preventDefault(); return; } const a = e.target.closest('a'); if (a) pose(a); }, true);
    window.addEventListener('pageshow', e => { if (e.persisted) { liens.forEach(l => l.classList.remove('sur')); if (ici) pose(ici); else dock.classList.remove('a-lens'); } });
  }
  /* cartes d'offre */
  const swPh = $('#swPh');
  const etatCarte = c => {
    const k = c.dataset.k, rows = $$('.sel [role="radio"]', c), b = rows.find(x => x.getAttribute('aria-checked') === 'true');
    const f = b ? rows.indexOf(b) : Number(c.dataset.f || 0);
    const o = $$('.opt .op', c).filter(i => i.getAttribute('aria-pressed') === 'true').map(i => +i.dataset.o);
    const mois = c.dataset.mois === '1', achat = c.dataset.achat === '1';
    let v;
    const nf = Number(c.dataset.nf || 0);
    if (k === 'site') v = nf ? Math.floor(+$('.prix', c).dataset.b * 100 / nf) / 100 : +$('.prix', c).dataset.b + (swPh && swPh.checked ? 350 : 0);
    else if (k === 'app') v = nf ? Math.floor(+$('.prix', c).dataset.b * 100 / nf) / 100 : +$('.prix', c).dataset.b;
    else if (b && b.dataset.p) v = +(mois && b.dataset.m ? b.dataset.m : b.dataset.p) + $$('.opt .op', c).filter(i => i.getAttribute('aria-pressed') === 'true').reduce((s, i) => s + Number(i.dataset.p), 0);
    else v = null;
    return { k, f, o, mois, achat, nf, ph: k === 'site' && swPh && swPh.checked, v };
  };
  const repere = c => { const s = $('.sel', c); if (!s) return; const b = $('[aria-checked="true"]', s); if (!b) return; s.style.setProperty('--y', b.offsetTop + 'px'); s.style.setProperty('--h', b.offsetHeight + 'px'); s.style.setProperty('--x', b.offsetLeft + 'px'); s.style.setProperty('--w', b.offsetWidth + 'px'); const dd = $('[data-dd]', c); if (dd && b.dataset.d) dd.textContent = b.dataset.d; };
  const majCarte = c => {
    const E = etatCarte(c); prix($('.prix', c), E.v);
    const u = $('[data-u]', c); if (u) u.textContent = E.mois ? '€/mois' : '€/an';
    const bm = $('.bascule[data-mo]', c); if (bm) bm.hidden = E.v == null;
    if (E.k === 'site' || E.k === 'app') { const d = $('.dt', c), un = $('.px .u', c), sv = c.dataset.sv || 9; d.innerHTML = E.nf ? `sur ${E.nf} mois sans frais, + ${sv}&nbsp;€ de suivi${E.ph ? '<br>photos : 350&nbsp;€ à la commande' : ''}` : `+ ${sv}&nbsp;€ par mois de suivi`; if (un) un.textContent = E.nf ? '€/mois' : '€'; }
    repere(c);
  };
  const cartes = $$('[data-of]');
  cartes.forEach(c => {
    $$('.sel [role="radio"]', c).forEach(b => b.addEventListener('click', () => { $$('.sel [role="radio"]', c).forEach(x => x.setAttribute('aria-checked', String(x === b))); majCarte(c); }));
    $$('.opt .op', c).forEach(i => i.addEventListener('click', () => { i.setAttribute('aria-pressed', String(i.getAttribute('aria-pressed') !== 'true')); majCarte(c); }));
    const bm = $('.bascule[data-mo]', c);
    if (bm) $$('button', bm).forEach(b => b.addEventListener('click', () => { bm.dataset.v = b.dataset.v; $$('button', bm).forEach(x => x.setAttribute('aria-pressed', String(x === b))); c.dataset.mois = b.dataset.v; majCarte(c); }));
    const bn = $('.bascule[data-nf]', c);
    if (bn) { const pose = () => { const b = $('[aria-pressed="true"]', bn); if (b) { bn.style.setProperty('--x', b.offsetLeft + 'px'); bn.style.setProperty('--w', b.offsetWidth + 'px'); } };
      $$('button', bn).forEach(b => b.addEventListener('click', () => { $$('button', bn).forEach(x => x.setAttribute('aria-pressed', String(x === b))); c.dataset.nf = b.dataset.v; pose(); majCarte(c); }));
      pose(); addEventListener('resize', pose); document.fonts && document.fonts.ready.then(pose); }
    const ba = $('.bascule[data-ap]', c);
    if (ba) $$('button', ba).forEach(b => b.addEventListener('click', () => { ba.dataset.v = b.dataset.v; $$('button', ba).forEach(x => x.setAttribute('aria-pressed', String(x === b))); c.dataset.achat = b.dataset.v; majCarte(c); }));
    /* un clic n'importe où sur la carte ouvre le devis, avec ce qui a été choisi */
    c.addEventListener('click', e => { if (e.target.closest('.sel,.opt,.bascule,a')) return; demandeDe(); });
    repere(c);
  });
  addEventListener('resize', () => cartes.forEach(repere));
  document.fonts && document.fonts.ready.then(() => cartes.forEach(repere));
  const vraies = $('.vraies');
  if (swPh) swPh.addEventListener('change', () => { if (vraies) vraies.classList.toggle('on', swPh.checked); $$('[data-of][data-k="site"]').forEach(c => majCarte(c)); });

  /* carrousels tactiles : le sens du geste est décidé au départ ; vertical, les cartes restent immobiles */
  const verrou = el => {
    if (!el || !tactile) return; el.style.touchAction = 'pan-y'; el.style.overflowY = 'hidden'; let x0 = 0, y0 = 0, s0 = 0, t0 = 0, axe = null, dx = 0;
    el.addEventListener('touchstart', e => { const t = e.touches[0]; x0 = t.clientX; y0 = t.clientY; s0 = el.scrollLeft; t0 = performance.now(); axe = null; dx = 0; }, { passive: true });
    el.addEventListener('touchmove', e => {
      const t = e.touches[0]; dx = t.clientX - x0; const dy = t.clientY - y0;
      if (!axe && (Math.abs(dx) > 7 || Math.abs(dy) > 7)) axe = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (axe === 'x') { e.preventDefault(); el.style.scrollSnapType = 'none'; el.scrollLeft = s0 - dx; }
    }, { passive: false });
    el.addEventListener('touchend', () => {
      if (axe !== 'x') return; const v = dx / Math.max(1, performance.now() - t0), cible = s0 - dx - v * 220;
      const pad = parseFloat(getComputedStyle(el).scrollPaddingLeft) || 0, kids = [...el.children];
      let best = 0, bd = 1e9; kids.forEach(k => { const x = k.offsetLeft - el.firstElementChild.offsetLeft; const d = Math.abs(x - cible); if (d < bd) { bd = d; best = x; } });
      el.scrollTo({ left: Math.max(0, best + (pad ? 0 : 0)), behavior: 'smooth' }); setTimeout(() => { el.style.scrollSnapType = ''; }, 500);
    }, { passive: true });
  };
  $$('[data-grp], .rail, #gpSim').forEach(verrou);
  /* points sous les carrousels mobiles */
  $$('[data-grp]').forEach(g => {
    const d = g.nextElementSibling; if (!d || !d.classList.contains('dots')) return;
    d.innerHTML = '<i></i>'.repeat(g.children.length);
    const maj = () => { const n = [...g.children].filter(x => !x.hidden).length; const w = g.scrollWidth - g.clientWidth; const k = w > 0 ? Math.round(g.scrollLeft / w * (n - 1)) : 0; $$('i', d).forEach((x, j) => x.classList.toggle('on', j === k)); };
    g.addEventListener('scroll', maj, { passive: true }); maj();
  });

  /* rails : glisser à la souris, flèches, défilement lent tant que personne n'y touche */
  const rails = [];
  const rail = el => {
    if (!el) return; const R = { el, pos: el.scrollLeft, attente: performance.now() + 1500, vis: false, fin: 0 }; rails.push(R);
    const tiens = ms => { R.attente = performance.now() + ms; R.pos = el.scrollLeft; el.style.scrollSnapType = ''; };
    if (!tactile) { let x0 = 0, s0 = 0, bas = false;
      el.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; bas = true; el.moved = false; x0 = e.clientX; s0 = el.scrollLeft; tiens(1e9); });
      addEventListener('pointermove', e => { if (!bas) return; const d = e.clientX - x0; if (Math.abs(d) > 6) { el.moved = true; el.classList.add('drag'); } if (el.moved) el.scrollLeft = s0 - d; });
      addEventListener('pointerup', () => { if (!bas) return; bas = false; el.classList.remove('drag'); setTimeout(() => el.moved = false, 30); tiens(3000); });
      el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') tiens(1e9); });
      el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && !bas) tiens(1200); });
    }
    el.addEventListener('touchstart', () => tiens(1e9), { passive: true });
    el.addEventListener('touchend', () => tiens(5000), { passive: true });
    el.addEventListener('wheel', () => tiens(4000), { passive: true });
    el.addEventListener('focusin', () => tiens(1e9));
    el.addEventListener('click', e => { if (el.moved) { e.preventDefault(); e.stopPropagation(); } }, true);
    new IntersectionObserver(e => { R.vis = e[0].isIntersecting; }, { threshold: .2 }).observe(el);
    R.tiens = tiens; return R;
  };
  const vitesse = tactile ? 22 : 28; let tP = performance.now();
  const derive = t => {
    const dt = Math.min(64, t - tP); tP = t;
    if (!reduit) rails.forEach(R => {
      if (!R.vis || document.hidden || t < R.attente) return;
      const el = R.el, max = el.scrollWidth - el.clientWidth; if (max <= 4) return;
      if (Math.abs(el.scrollLeft - Math.round(R.pos)) > 2) R.pos = el.scrollLeft;
      if (R.pos >= max - 1) { if (!R.fin) R.fin = t; else if (t - R.fin > 2200) { R.fin = 0; el.style.scrollSnapType = ''; el.scrollTo({ left: 0, behavior: 'smooth' }); R.pos = 0; R.attente = t + 2400; } return; }
      el.style.scrollSnapType = 'none'; R.pos = Math.min(max, R.pos + vitesse * dt / 1000); el.scrollLeft = R.pos;
    });
    requestAnimationFrame(derive);
  };
  requestAnimationFrame(derive);
  addEventListener('touchstart', () => rails.forEach(R => { R.attente = Math.max(R.attente, performance.now() + 6000); }), { passive: true });
  $$('[data-rail]').forEach(b => b.addEventListener('click', () => { const R = rails.find(x => x.el.id === b.dataset.rail); if (!R) return; R.tiens(8000); R.el.scrollBy({ left: Number(b.dataset.d) * R.el.clientWidth * .7, behavior: 'smooth' }); setTimeout(() => R.pos = R.el.scrollLeft, 700); }));

  /* reportages */
  const K = { scene: 'Concert', public: 'Festival', corp: 'Événementiel et institutions', ident: 'Identités visuelles', camp: 'Campagnes', edit: 'Éditions' };
  // trois familles de reportages : concerts et festivals, événementiel et institutions, portraits et métiers
  const CAT = r => r.k === 'corp' ? (r.id === 'fl-auto-photo' ? 'metier' : 'inst') : 'concert';
  const FI = [['tout', 'Tout'], ['concert', 'Concerts et festivals'], ['inst', 'Événementiel et institutions'], ['metier', 'Portraits et métiers']];
  const GRAPH = window.GRAPH || [];
  const trouve = id => REPS.find(x => x.id === id) || GRAPH.find(x => x.id === id);
  const REPS = window.REPS || []; let filtre = 'tout';
  const railR = $('#rail'), chips = $('#chips');
  const RARES = ['helena', 'franglish', 'rimk', 'la-fouine', 'philippe-katerine', 'gael-faye'];
  const dessine = () => {
    if (!railR) return;
    const L = filtre === 'tout' ? REPS : REPS.filter(r => CAT(r) === filtre);
    let h = '';
    L.forEach((r, i) => {
      h += `<a class="rc${RARES.includes(r.id) ? ' rare' : ''}" href="/${r.id}/" data-r="${r.id}"><span class="im"><img src="/p/t/${r.ph[0]}.webp" alt="" loading="${i < 8 ? 'eager' : 'lazy'}" decoding="async"><span class="rafale" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></span></span><span class="lab"><b>${r.t}</b><span>${K[r.k] || ''}</span><small>${r.ph.length} photos</small></span></a>`;
    });
    railR.innerHTML = h; rangs(railR); if (railR.classList.contains('vu') && !reduit) { railR.classList.remove('vu'); void railR.offsetWidth; requestAnimationFrame(() => railR.classList.add('vu')); } railR.scrollLeft = 0; const R = rails.find(x => x.el === railR); if (R) { R.pos = 0; R.fin = 0; R.attente = performance.now() + 1500; }
  };
  if (railR) {
    rail(railR);
    FI.forEach(([k, l], i) => {
      const n = k === 'tout' ? REPS.length : REPS.filter(r => CAT(r) === k).length; if (!n) return;
      const b = document.createElement('button'); b.innerHTML = `${l}<small>${n}</small>`; b.setAttribute('aria-pressed', String(!i));
      b.addEventListener('click', () => { $$('button', chips).forEach(x => x.setAttribute('aria-pressed', String(x === b))); filtre = k; dessine(); });
      chips.appendChild(b);
    });
    dessine();
    /* survol : la carte passe en rafale et montre quatre images du reportage */
    if (!tactile && !reduit) {
      let raf = null;
      const stop = () => { if (!raf) return; clearInterval(raf.t); raf.c.classList.remove('raf'); raf.img.src = `/p/t/${raf.r.ph[0]}.webp`; $$('.rafale i', raf.c).forEach((x, j) => x.classList.toggle('on', !j)); raf = null; };
      railR.addEventListener('pointerover', e => {
        const c = e.target.closest('.rc'); if (!c || (raf && raf.c === c)) return; stop();
        const r = REPS.find(x => x.id === c.dataset.r); if (!r || r.ph.length < 2) return;
        const img = $('.im img', c), L = r.ph.slice(0, 4); L.forEach(p => { const x = new Image(); x.src = `/p/t/${p}.webp`; });
        let j = 0; raf = { c, img, r, t: setInterval(() => { j = (j + 1) % L.length; img.src = `/p/t/${L[j]}.webp`; $$('.rafale i', c).forEach((x, q) => x.classList.toggle('on', q === j)); }, 1100) }; c.classList.add('raf');
      });
      railR.addEventListener('pointerleave', stop);
      railR.addEventListener('pointerout', e => { if (raf && !raf.c.contains(e.relatedTarget)) stop(); });
    }
    railR.addEventListener('click', e => { const c = e.target.closest('[data-r]'); if (!c) return; const hr = c.getAttribute('href') || ''; if (hr && !hr.startsWith('#')) return; e.preventDefault(); ouvreGal(REPS.find(r => r.id === c.dataset.r)); });
  }
  rail($('#usages')); rail($('#reals'));
  /* toutes les cartes de rail arrivent de la même façon, l'une après l'autre, dès que le rail entre à l'écran */
  const vuR = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vu'); vuR.unobserve(e.target); } }), { threshold: .12 });
  $$('.rail').forEach(el => { rangs(el); if (reduit) el.classList.add('vu'); else vuR.observe(el); });

  /* cartes d'usage : un toucher retourne la carte */
  $$('.us[aria-pressed]').forEach(b => b.addEventListener('click', () => { const R = rails.find(x => x.el.id === 'usages'); if (R && R.el.moved) return; b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); }));

  /* galerie d'un reportage, puis la photo en grand */
  const gp = $('#gp'), gpG = $('#gpG'), lb = $('#lb'), lbI = $('#lbI'); const G = { r: null, i: 0 };
  let avantG = null;
  const ouvreGal = r => {
    if (!gp || !r) return; G.r = r;
    $('#gpK').textContent = K[r.k] || 'Reportage'; const gpf = $('.gp-f .d'); if (gpf) gpf.textContent = GRAPH.includes(r) ? 'Un projet graphique\u00a0?' : 'Un événement à photographier\u00a0?'; $('#gpT').textContent = r.t; $('#gpS').textContent = r.ph.length + ' photos';
    const RAT = window.RAT || {}; gpG.innerHTML = r.ph.map((p, i) => `<button data-i="${i}" aria-label="Agrandir la photo ${i + 1}" style="aspect-ratio:${RAT[p] || .75}"${i ? '' : ' class="une"'}><img src="${i ? `/p/t/${p}.webp` : `/p/${p}.jpg`}" width="640" height="${Math.round(640 / (RAT[p] || .75))}" alt="${r.t}, photo ${i + 1}" loading="${i < 6 ? 'eager' : 'lazy'}" decoding="async"></button>`).join('');
    gpG.querySelectorAll('img').forEach(im => { const ok = () => im.classList.add('ok'); if (im.complete) ok(); else im.addEventListener('load', ok, { once: true }); });
    const tous = GRAPH.includes(r) ? GRAPH : REPS; const autres = tous.filter(x => x !== r && x.k === r.k).concat(tous.filter(x => x !== r && x.k !== r.k)).slice(0, 4);
    $('#gpSim').innerHTML = autres.map(x => `<button data-r="${x.id}"><img src="/p/t/${x.ph[0]}.webp" alt="" loading="lazy"><b>${x.t}</b></button>`).join('');
    if (gp.hidden) { avantG = document.activeElement; gp.hidden = false; requestAnimationFrame(() => requestAnimationFrame(() => gp.classList.add('on'))); document.documentElement.style.overflow = 'hidden'; if (dock) dock.classList.add('cache'); setTimeout(() => $('#gpB').focus({ preventScroll: true }), 80); }
    gp.scrollTop = 0; try { history.replaceState(null, '', '#r=' + r.id); } catch (e) {}
    $$('button', gpG).forEach(b => b.classList.add('in'));
    compte('/galerie/' + r.id, 'Galerie : ' + r.t);
  };
  const fermeGal = () => { if (!gp || gp.hidden) return; fermeLb(); gp.classList.remove('on'); document.documentElement.style.overflow = ''; if (dock) dock.classList.remove('cache'); setTimeout(() => gp.hidden = true, 400); try { history.replaceState(null, '', location.pathname); } catch (e) {} if (avantG) avantG.focus({ preventScroll: true }); };
  /* visionneuse : la photo part de sa vignette, suit le doigt d'une image à l'autre, et retourne à sa place quand on la tire vers le bas */
  const RMV = matchMedia('(prefers-reduced-motion: reduce)').matches, ECART = 28;
  let V = null, fermant = 0;
  const monteLb = () => {
    if (V) return V;
    const f = document.createElement('div'); f.className = 'lb-f'; const st = document.createElement('div'); st.className = 'lb-s';
    const ims = [lbI, lbI.cloneNode(), lbI.cloneNode()]; ims[1].removeAttribute('id'); ims[2].removeAttribute('id');
    const vs = ims.map(im => { const v = document.createElement('div'); v.className = 'lb-v'; v.appendChild(im); st.appendChild(v); im.draggable = false; return v; });
    lb.prepend(st); lb.prepend(f);
    return V = { f, st, vs, ims, o: [0, 1, 2], x: 0, a: 0 };
  };
  const pasLb = () => innerWidth + ECART;
  const poseLb = x => { V.x = x; V.st.style.transform = x ? `translate3d(${x}px,0,0)` : ''; };
  const rangeLb = () => V.o.forEach((k, j) => { V.vs[k].style.transform = j === 1 ? '' : `translate3d(${(j - 1) * pasLb()}px,0,0)`; });
  const tailleLb = (im, q) => { const lw = innerWidth > 600 ? Math.min(innerWidth * .94, 1400) : innerWidth, lh = innerHeight * .86, w = Math.min(lw, lh * q); im.style.width = Math.round(w) + 'px'; im.style.height = Math.round(w / q) + 'px'; im.style.borderRadius = w >= innerWidth - 1 ? '0' : '6px'; };
  const vignLb = i => { const z = gp && !gp.hidden ? gpG : $('[data-rp]'); return z ? z.querySelector(`[data-i="${i}"] img`) : null; };
  const chargeLb = (k, i) => {
    const r = G.r, n = r.ph.length, p = r.ph[(i + n) % n], im = V.ims[k], RAT = window.RAT || {};
    if (im.dataset.p === p) { tailleLb(im, +im.dataset.q); return; }
    const v = vignLb((i + n) % n), q = RAT[p] || (v && v.naturalWidth ? v.naturalWidth / v.naturalHeight : .75);
    im.dataset.p = p; im.dataset.q = q; tailleLb(im, q); im.alt = `${r.t}, photo ${(i + n) % n + 1} sur ${n}`;
    im.src = v && v.complete && v.naturalWidth ? (v.currentSrc || v.src) : `/p/t/${p}.webp`;
    const g = new Image(); g.src = `/p/${p}.jpg`; const pret = () => { if (im.dataset.p !== p) return; if (!RAT[p] && g.naturalWidth) { im.dataset.q = g.naturalWidth / g.naturalHeight; tailleLb(im, +im.dataset.q); } im.src = g.src; };
    if (g.decode) g.decode().then(pret, pret); else g.onload = pret;
  };
  const marqueLb = () => { $$('.lb-src').forEach(e => e.classList.remove('lb-src')); const v = vignLb(G.i); if (v && !lb.hidden) v.parentNode.classList.add('lb-src'); };
  const majLb = () => { const n = G.r.ph.length; $('#lbC').textContent = (G.i + 1) + ' / ' + n; V.vs[V.o[0]].style.visibility = V.vs[V.o[2]].style.visibility = n > 1 ? '' : 'hidden'; V.ims.forEach((im, k) => im.setAttribute('aria-hidden', k === V.o[1] ? 'false' : 'true')); marqueLb(); };
  /* trajet entre la vignette et la photo en grand : même cadrage au départ, le recadrage s'ouvre en route */
  const trajetLb = (im, v) => {
    const a = v.getBoundingClientRect(), b = im.getBoundingClientRect(); if (!a.width || !b.width) return null;
    const e = Math.max(a.width / b.width, a.height / b.height), ix = Math.max(0, (b.width - a.width / e) / 2), iy = Math.max(0, (b.height - a.height / e) / 2), ry = parseFloat(getComputedStyle(v).borderTopLeftRadius) || parseFloat(getComputedStyle(v.parentNode).borderTopLeftRadius) || 0;
    return { transform: `translate(${a.left + a.width / 2 - b.left - b.width / 2}px,${a.top + a.height / 2 - b.top - b.height / 2}px) scale(${e})`, clipPath: `inset(${iy}px ${ix}px ${iy}px ${ix}px round ${ry / e}px)` };
  };
  const PLEIN = im => ({ transform: 'translate(0px,0px) scale(1)', clipPath: `inset(0px 0px 0px 0px round ${im.style.borderRadius || '0px'})` });
  const arretLb = () => { if (V && V.a) { cancelAnimationFrame(V.a); V.a = 0; } };
  const ressortLb = (v0, fin) => {
    arretLb(); if (RMV) { poseLb(0); if (fin) fin(); return; }
    let x = V.x, v = v0, t0 = performance.now();
    const f = t => { let dt = Math.min(.12, (t - t0) / 1000); t0 = t; for (let n = Math.max(1, Math.ceil(dt / .006)), h = dt / n, i = 0; i < n; i++) { v += (-240 * x - 29 * v) * h; x += v * h; } if (Math.abs(x) < .5 && Math.abs(v) < 12) { V.a = 0; poseLb(0); if (fin) fin(); return; } poseLb(x); V.a = requestAnimationFrame(f); };
    V.a = requestAnimationFrame(f);
  };
  /* photo suivante ou précédente : les rôles tournent tout de suite, la rangée rattrape sa place avec l'élan du geste */
  const vaLb = (d, v0) => {
    const n = G.r.ph.length; if (n < 2 || fermant) return; arretLb();
    G.i = (G.i + d + n) % n; V.o = d > 0 ? [V.o[1], V.o[2], V.o[0]] : [V.o[2], V.o[0], V.o[1]];
    chargeLb(V.o[d > 0 ? 2 : 0], G.i + d); rangeLb(); poseLb(V.x + d * pasLb()); majLb(); ressortLb(v0 || 0);
  };
  const finLb = () => { fermant = 0; lb.hidden = true; lb.classList.remove('tire'); $$('.lb-src').forEach(e => e.classList.remove('lb-src')); if (V) { V.ims.forEach(im => { im.getAnimations().forEach(a => a.cancel()); im.style.transform = ''; }); V.f.style.cssText = ''; poseLb(0); } };
  const ouvreLb = i => {
    const r = G.r, n = r.ph.length; if (fermant) { clearTimeout(fermant); finLb(); }
    monteLb(); arretLb(); G.i = (i + n) % n; chargeLb(V.o[1], G.i); if (n > 1) { chargeLb(V.o[0], G.i - 1); chargeLb(V.o[2], G.i + 1); } rangeLb(); poseLb(0);
    const neuf = lb.hidden; if (neuf) { lb.hidden = false; lb.offsetWidth; lb.classList.add('on'); $('#lbX').focus({ preventScroll: true }); }
    const im = V.ims[V.o[1]], v = vignLb(G.i), de = neuf && !RMV && v ? trajetLb(im, v) : null;
    majLb();
    if (de) im.animate([de, PLEIN(im)], { duration: 520, easing: 'cubic-bezier(.2,.85,.2,1)' });
    else if (neuf) im.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 260, easing: 'ease-out' });
  };
  const fermeLb = () => {
    if (!lb || lb.hidden || fermant) return; arretLb(); poseLb(0);
    const im = V.ims[V.o[1]], v = vignLb(G.i), ici = im.style.transform || 'translate(0px,0px) scale(1)';
    if (v && !RMV) v.scrollIntoView({ block: 'nearest', behavior: 'instant' });
    im.style.transform = ''; const vers = v && !RMV ? trajetLb(im, v) : null;
    V.f.style.transition = ''; V.f.style.opacity = ''; lb.classList.remove('on');
    if (vers) { im.animate([Object.assign(PLEIN(im), { transform: ici }), vers], { duration: 420, easing: 'cubic-bezier(.3,.75,.2,1)', fill: 'forwards' }); }
    else im.animate([{ transform: ici, opacity: 1 }, { transform: ici, opacity: 0 }], { duration: 240, fill: 'forwards' });
    fermant = setTimeout(() => { finLb(); if (v && v.parentNode.focus) v.parentNode.focus({ preventScroll: true }); }, vers ? 430 : 250);
  };
  if (gp) {
    $('#gpB').addEventListener('click', fermeGal);
    gpG.addEventListener('click', e => { const b = e.target.closest('[data-i]'); if (b) ouvreLb(+b.dataset.i); });
    $('#gpSim').addEventListener('click', e => { const b = e.target.closest('[data-r]'); if (b) ouvreGal(trouve(b.dataset.r)); });
    /* le bouton mène aux formules de la page du service */
    $('#gpGo').addEventListener('click', () => { const r = G.r, graph = r && { ident: 1, camp: 1, edit: 1 }[r.k]; fermeGal(); const [pg, an] = graph ? ['/metiers/culture/', 'saison'] : ['/metiers/photographie/', 'formules']; const c = location.pathname === pg && document.getElementById(an); if (c) c.scrollIntoView({ behavior: reduit ? 'auto' : 'smooth' }); else location.href = pg + '#' + an; });
    $('#lbP').addEventListener('click', () => vaLb(-1)); $('#lbN').addEventListener('click', () => vaLb(1)); $('#lbX').addEventListener('click', fermeLb);
    lb.addEventListener('click', e => { if (!e.target.closest('img,button')) fermeLb(); });
    /* geste : le sens est décidé au départ ; à l'horizontale la rangée suit le doigt, vers le bas la photo se détache et le fond s'éclaircit */
    let g = null;
    const zoome = () => window.visualViewport && visualViewport.scale > 1.02;
    const gDeb = e => { if (e.touches.length > 1 || zoome() || fermant || !V) { g = null; return; } const t = e.touches[0]; arretLb(); g = { x: t.clientX, y: t.clientY, x0: V.x, s: 0, dx: 0, dy: 0, vx: 0, vy: 0, lx: t.clientX, ly: t.clientY, lt: e.timeStamp }; };
    lb.addEventListener('touchstart', gDeb, { passive: true });
    const gMvt = e => {
      if (!g) return; if (e.touches.length > 1) { const s = g.s; g = null; if (s === 1) ressortLb(0); else if (s === 2) lacheLb(); return; }
      const t = e.touches[0]; g.dx = t.clientX - g.x; g.dy = t.clientY - g.y;
      if (!g.s) { if (Math.hypot(g.dx, g.dy) < 8) return; g.s = Math.abs(g.dx) > Math.abs(g.dy) ? 1 : g.dy > 0 ? 2 : 3; if (g.s === 2) lb.classList.add('tire'); }
      if (e.cancelable) e.preventDefault();
      const dt = e.timeStamp - g.lt; if (dt > 0) { g.vx = .6 * (t.clientX - g.lx) / dt + .4 * g.vx; g.vy = .6 * (t.clientY - g.ly) / dt + .4 * g.vy; g.lx = t.clientX; g.ly = t.clientY; g.lt = e.timeStamp; }
      if (g.s === 1) poseLb(g.x0 + (G.r.ph.length > 1 ? g.dx : g.dx * .25));
      else if (g.s === 2) { const dy = Math.max(0, g.dy), k = Math.max(.5, 1 - dy / innerHeight * .8); V.ims[V.o[1]].style.transform = `translate(${g.dx * .9}px,${dy}px) scale(${k})`; V.f.style.transition = 'none'; V.f.style.opacity = Math.max(0, 1 - dy / (innerHeight * .45)); }
    };
    lb.addEventListener('touchmove', gMvt, { passive: false });
    const lacheLb = () => { const im = V.ims[V.o[1]], ici = im.style.transform; lb.classList.remove('tire'); V.f.style.transition = ''; V.f.style.opacity = ''; im.style.transform = ''; if (ici && !RMV) im.animate([{ transform: ici }, { transform: 'translate(0px,0px) scale(1)' }], { duration: 420, easing: 'cubic-bezier(.3,1.35,.5,1)' }); };
    const finGeste = e => {
      if (!g) return; const o = g; g = null;
      if (o.s === 1) { const W = innerWidth, seul = G.r.ph.length < 2, d = seul ? 0 : (V.x < -W * .2 || o.vx < -.45) && V.x < 0 ? 1 : (V.x > W * .2 || o.vx > .45) && V.x > 0 ? -1 : 0; if (d) vaLb(d, o.vx * 1000); else ressortLb(o.vx * 1000); }
      else if (o.s === 2) { if (e.type === 'touchend' && (o.dy > 110 || o.vy > .55)) fermeLb(); else lacheLb(); }
    };
    lb.addEventListener('touchend', finGeste, { passive: true }); lb.addEventListener('touchcancel', finGeste, { passive: true });
    /* à la souris, le même geste : on attrape la photo, on la lance vers la suivante ou on la tire vers le bas pour refermer */
    let souris = 0, glisse = 0;
    const faux = (e, type) => ({ touches: [{ clientX: e.clientX, clientY: e.clientY }], timeStamp: e.timeStamp, type, cancelable: false });
    lb.addEventListener('dragstart', e => e.preventDefault());
    lb.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button || !e.target.closest('img')) return; souris = 1; glisse = 0; gDeb(faux(e, 'touchstart')); });
    lb.addEventListener('pointermove', e => { if (!souris) return; gMvt(faux(e, 'touchmove')); if (g && g.s && !glisse) { glisse = 1; lb.classList.add('saisi'); try { lb.setPointerCapture(e.pointerId); } catch (_) {} } });
    const finSouris = e => { if (!souris) return; souris = 0; lb.classList.remove('saisi'); finGeste(faux(e, e.type === 'pointerup' ? 'touchend' : 'touchcancel')); };
    lb.addEventListener('pointerup', finSouris); lb.addEventListener('pointercancel', finSouris);
    lb.addEventListener('click', e => { if (glisse) { glisse = 0; e.stopImmediatePropagation(); } }, true);
    addEventListener('resize', () => { if (V && !lb.hidden) { V.ims.forEach(im => im.dataset.q && tailleLb(im, +im.dataset.q)); rangeLb(); } });
    addEventListener('keydown', e => { if (!lb.hidden) { if (e.key === 'ArrowRight') vaLb(1); else if (e.key === 'ArrowLeft') vaLb(-1); else if (e.key === 'Escape') fermeLb(); } else if (!gp.hidden && e.key === 'Escape') fermeGal(); });
  }
  document.addEventListener('click', e => {
    const c = e.target.closest('[data-r]'); if (!c || c.closest('#rail') || c.closest('#gpSim') || !gp) return;
    // une carte qui mène à la page du reportage y mène : même présentation partout (galerie, contact, pied de page)
    const hr = c.getAttribute('href') || ''; if (hr && !hr.startsWith('#')) return;
    const r = trouve(c.dataset.r); if (!r) return; e.preventDefault(); ouvreGal(r);
  });
  /* page d'un reportage : les photos s'ouvrent en grand dans la même visionneuse */
  const rp = $('[data-rp]');
  if (rp && lb) rp.addEventListener('click', e => { const a = e.target.closest('[data-i]'); const r = trouve(rp.dataset.rp); if (!a || !r) return; e.preventDefault(); G.r = r; ouvreLb(+a.dataset.i); });
  const h = location.hash.match(/^#r=([\w-]+)/);
  if (h) { const r = trouve(h[1]); if (r && gp) setTimeout(() => ouvreGal(r), 300); else { const go = { soute: '/projets/la-soute/', marelle: '/projets/mjc-la-marelle/' }[h[1]]; if (go) location.replace(go); else { const t = $('#travaux'); if (t) setTimeout(() => t.scrollIntoView(), 200); } } }

  /* feuilles */
  const voile = $('#voile'); let ouverte = null, avant = null;
  const ouvreF = id => { const s = $(id); if (!s) return; { const fm = $('.fin-m', s), f0 = $('form', s); if (fm && !fm.hidden) { fm.hidden = true; if (f0) f0.hidden = false; } } if (ouverte && ouverte !== s) { ouverte.classList.remove('on'); ouverte.hidden = true; } else avant = document.activeElement; s.hidden = false; requestAnimationFrame(() => requestAnimationFrame(() => { s.classList.add('on'); voile.classList.add('on'); })); ouverte = s; document.documentElement.style.overflow = 'hidden'; if (dock) dock.classList.add('cache'); setTimeout(() => { const f = $('.x', s); if (f) f.focus({ preventScroll: true }); }, 80); };
  const fermeF = () => { if (!ouverte) return; const s = ouverte; s.classList.remove('on'); voile.classList.remove('on'); document.documentElement.style.overflow = ''; if (dock) dock.classList.remove('cache'); setTimeout(() => { if (!s.classList.contains('on')) s.hidden = true; }, 600); ouverte = null; if (avant) avant.focus({ preventScroll: true }); };
  voile.addEventListener('click', fermeF); $$('[data-close]').forEach(b => b.addEventListener('click', fermeF));
  addEventListener('keydown', e => { if (e.key === 'Escape' && ouverte) fermeF(); });
  $$('[data-legal]').forEach(b => b.addEventListener('click', () => ouvreF('#shL')));
  $$('[data-msg]').forEach(b => b.addEventListener('click', e => { e.stopPropagation(); ouvreF('#shM'); setTimeout(() => $('#ecrire [name=nom]').focus({ preventScroll: true }), 450); }));

  /* après l'envoi : la feuille reste ouverte et montre la suite, étape par étape */
  const merci = (form, mail) => {
    const s = form.closest('.sheet'); let m = $('.fin-m', s);
    if (!m) { m = document.createElement('div'); m.className = 'sh-b fin2 fin-m'; m.setAttribute('aria-live', 'polite'); s.appendChild(m); }
    const e = String(mail || '').replace(/[<>&"]/g, '');
    const etapes = [['Accusé de réception', 'Envoyé à ' + e], ['Sous 48 heures', 'Notre réponse, avec un devis si votre projet s’y prête.'], ['À votre accord', 'Le projet démarre.']];
    m.innerHTML = `<span class="ok-i">${ico('ok')}</span><h3 class="d">Message envoyé<span class="it">La suite, étape par étape</span></h3><ol class="suite">${etapes.map((x, k) => `<li class="${k ? '' : 'on'}" style="--k:${k}"><b>${x[0]}</b><span>${x[1]}</span></li>`).join('')}</ol><div class="act2"><button type="button" class="bt" data-fin>Fermer</button></div>`;
    form.hidden = true; m.hidden = false; $('[data-fin]', m).addEventListener('click', fermeF);
    const x = $('.x', s); if (x) x.focus({ preventScroll: true });
  };
  /* envoi par le service de formulaires (Supabase) */
  const envoie = async champs => {
    const r = await fetch('https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/formulaire', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(Object.assign({ _template: 'table', _captcha: 'false' }, champs)) });
    if (!r.ok) throw new Error('envoi'); return r;
  };
  const mailOk = m => /^\S+@\S+\.\S+$/.test(m || '');

  /* demande de devis : plus de configurateur. Le prix se compose sur les pages ; le bouton ouvre le message, avec le récapitulatif du module s'il y en a un. */
  const recap = b => {
    const t = (r, s) => { const e = r.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
    const m = b && b.closest('[data-sz],[data-au],[data-tq],.bl,.of[data-fm]');
    if (!m) return '';
    if (m.matches('[data-sz]')) {
      const n = +m.querySelector('#sz-n').value, s = +m.querySelector('#sz-p').value, dc = m.querySelector('[data-b=dec]').checked, l = [dc ? 'Saison, ' + n + ' événement' + (n > 1 ? 's' : '') + ' à annoncer :' : 'Saison :'];
      if (m.querySelector('[data-b=bro]').checked) l.push('- Brochure de saison, ' + t(m, '[data-px=bro]'));
      if (m.querySelector('[data-b=dec]').checked) l.push('- Déclinaisons, ' + t(m, '[data-px=dec]'));
      if (s) l.push('- Photographie de scène, ' + s + ' soirée' + (s > 1 ? 's' : '') + ', ' + t(m, '[data-px=ph]'));
      return l.join('\n') + '\nTotal affiché : ' + t(m, '[data-tot]') + '.\n\n';
    }
    if (m.matches('[data-au]')) { const n = +m.querySelector('#au-n').value; return 'Audit, ' + n + ' service' + (n > 1 ? 's' : '') + '.\nTotal affiché : ' + t(m, '[data-tot]') + '.\n\n'; }
    if (m.matches('[data-tq]')) { const l = [...m.querySelectorAll('[data-liste] li')].map(li => '- ' + [...li.children].map(c => c.textContent.trim()).join(', ')); return l.length ? 'Devis composé sur la page Tarifs :\n' + l.join('\n') + '\nTotal affiché : ' + t(m, '[data-tot]') + (t(m, '[data-mois]') ? ', ' + t(m, '[data-mois]') : '') + '.\n\n' : ''; }
    if (m.matches('.of')) { /* « Sur mesure » existe en site et en outil : la demande dit lequel, et le suivi du site */
      const web = location.pathname.startsWith('/metiers/sites'), out = location.pathname.startsWith('/metiers/outils');
      return 'Formule ' + m.dataset.fm.replace(/^Sur mesure/, web ? 'Site sur mesure' : out ? 'Outil sur mesure' : 'Sur mesure').replace(/ €\)$/, web ? ' €, puis 9 € par mois)' : ' €)') + '.\n\n'; }
    const h = t(m, 'h3'); return h ? 'Formule ' + h + ' (' + t(m, '.bl-p small') + ' ' + t(m, '.bl-p b') + ' €).\n\n' : '';
  };
  const titreM = x => { const h = $('#shMT'); if (h) h.textContent = x; };
  const demande = b => {
    /* hors d'un module de prix, la demande passe par la page du service concerné */
    if (!b || !b.closest('[data-sz],[data-au],[data-tq],.bl,.of[data-fm]')) {
      const k = b && b.dataset.k, v = { evenement: '/metiers/photographie/#formules', annee: '/metiers/photographie/#formules', mariage: '/metiers/photographie/#formules', site: '/metiers/sites/#offre', app: '/metiers/outils/#offre', identite: '/metiers/culture/#saison', campagne: '/metiers/culture/#saison', edition: '/metiers/culture/#saison' }[k] || '/tarifs/';
      const [ch, an] = v.split('#');
      if (location.pathname === ch && an && document.getElementById(an)) document.getElementById(an).scrollIntoView({ behavior: 'smooth' }); else location.href = v;
      return;
    }
    const f = $('#ecrire'); if (!f) { location.href = '/contact/'; return; }
    const ta = f.querySelector('[name=message]'), r = recap(b);
    if (r && (!ta.value || ta.dataset.auto === ta.value)) { ta.value = r; ta.dataset.auto = r; }
    f.dataset.sujet = 'Demande de devis depuis studioes.fr'; titreM('Demander un devis');
    ouvreF('#shM'); setTimeout(() => f.querySelector('[name=nom]').focus({ preventScroll: true }), 450); compte('devis-ouvert', 'Ouverture du devis');
  };
  const demandeDe = () => demande(null);
  $$('[data-est]').forEach(b => b.addEventListener('click', e => { e.stopPropagation(); demande(b); }));
  $$('[data-msg]').forEach(b => b.addEventListener('click', () => { const f = $('#ecrire'); if (f) delete f.dataset.sujet; titreM('Écrire un message'); }, true));

  /* message libre */
  const form = $('#ecrire');
  if (form) form.addEventListener('submit', async e => {
    e.preventDefault(); const d = Object.fromEntries(new FormData(form)); if (d._honey) return;
    if (!d.nom) { toast('Indiquez votre nom ou celui de votre structure.'); return; }
    if (!mailOk(d.email)) { toast('Cette adresse e-mail semble incomplète.'); return; }
    if (!d.message) { toast('Décrivez votre projet en quelques mots.'); return; }
    const bt = $('button[type=submit]', form); bt.disabled = true; bt.classList.add('charge');
    try { await envoie({ _subject: form.dataset.sujet || 'Nouveau message depuis studioes.fr', Nom: d.nom, Email: d.email, 'Téléphone': d.tel || '', Message: d.message }); form.reset(); merci(form, d.email); compte('message-envoye', 'Message envoyé'); }
    catch (er) { toast('L’envoi n’a pas abouti. Réessayez ou écrivez à contact@studioes.fr.'); }
    bt.disabled = false; bt.classList.remove('charge');
  });

  /* appel de 30 min : fenêtre Cal.com par-dessus le site, nouvel onglet en secours */
  const CAL = 'https://cal.com/studioes/30min'; let calPret = false, calLance = false;
  const calCharge = () => {
    if (calLance) return; calLance = true;
    try {
      (function (C, A, L) { const p = function (a, ar) { a.q.push(ar); }; const d = C.document; C.Cal = C.Cal || function () { const cal = C.Cal; const ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; const s = d.createElement('script'); s.src = A; s.onload = () => { calPret = true; }; d.head.appendChild(s); cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const ns = ar[1]; api.q = api.q || []; if (typeof ns === 'string') { cal.ns[ns] = cal.ns[ns] || api; p(cal.ns[ns], ar); p(cal, ['initNamespace', ns]); } else p(cal, ar); return; } p(cal, ar); }; })(window, 'https://app.cal.com/embed/embed.js', 'init');
      Cal('init', 'rdv', { origin: 'https://app.cal.com' });
      Cal.ns.rdv('ui', { theme: 'light', hideEventTypeDetails: false, layout: 'month_view', cssVarsPerTheme: { light: { 'cal-brand': '#141414', 'cal-brand-emphasis': '#2a2a2a', 'cal-brand-text': '#ffffff' } } });
      Cal.ns.rdv('on', { action: 'bookingSuccessful', callback: () => compte('rdv-pris', 'Rendez-vous pris') });
    } catch (e) {}
  };
  const ouvreCal = () => {
    compte('rdv-ouvert', 'Ouverture de l’agenda');
    /* l'agenda s'ouvre toujours par-dessus le site : fenêtre Cal.com si son script est prêt, sinon notre propre feuille avec l'agenda intégré */
    const modale = () => { try { Cal.ns.rdv('modal', { calLink: 'studioes/30min', config: { layout: 'month_view', theme: 'light' } }); return true; } catch (e) { return false; } };
    if (calPret && window.Cal && Cal.ns && Cal.ns.rdv && modale()) return;
    calCharge(); const t0 = Date.now(); toast('Ouverture de l’agenda…');
    const attend = () => { if (calPret && window.Cal && Cal.ns && Cal.ns.rdv && modale()) return; if (Date.now() - t0 < 2500) return setTimeout(attend, 120); feuilleCal(); };
    attend();
  };
  const feuilleCal = () => {
    const f = $('#calF'); if (!f.src) f.src = 'https://app.cal.com/studioes/30min/embed?embed=&layout=month_view&theme=light&embedType=inline';
    ouvreF('#shC');
  };
  /* liens vers Fill et son espace client : un événement court par destination */
  document.addEventListener('click', e => { const a = e.target.closest('a[href^="https://fill.studioes.fr"]'); if (a) compte(/^https:\/\/fill\.studioes\.fr\/espace/.test(a.href) ? 'espace-fill' : 'fill', a.textContent.trim()); });
  document.addEventListener('click', e => { const b = e.target.closest('[data-cal]'); if (!b) return; e.preventDefault(); e.stopPropagation(); if (ouverte) fermeF(); ouvreCal(); });

  /* Cal.com ne se charge qu'à la demande (clic sur « Réserver un appel ») : aucun appel à un tiers avant */
})();

/* anciens ancrages */
(() => { const H = location.hash;
  if (H === '#mentions') { const b = document.querySelector('[data-legal]'); if (b) setTimeout(() => b.click(), 300); return; }
  if (H === '#devis' || H === '#estimer') { location.replace('/tarifs/'); return; }
  if (H === '#cal') { const b = document.querySelector('[data-cal]'); try { history.replaceState(null, '', location.pathname); } catch (e) {} if (b) setTimeout(() => b.click(), 300); return; }
  const vers = { '#photographie': '/metiers/photographie/', '#travaux': '/metiers/photographie/#reportages', '#web': '/metiers/sites/', '#realisations': '/realisations/', '#applications': '/metiers/outils/#offre', '#offre': '/metiers/photographie/#formules', '#offres': '/metiers/photographie/#formules' }[H];
  if (vers && !document.getElementById(H.slice(1))) { location.replace(vers); return; }
  const m = { '#rdv': 'contact' }[H]; const t = m && document.getElementById(m); if (t) setTimeout(() => t.scrollIntoView(), 200); })();

/* bannière : fondu entre les photos, une toutes les 5 secondes */
(function(){var f=document.querySelector('.h2p');if(!f||matchMedia('(prefers-reduced-motion: reduce)').matches)return;var im=[].slice.call(f.querySelectorAll('img')),c=document.getElementById('h2c'),k=0;
setInterval(function(){if(document.hidden)return;im[k].classList.remove('on');k=(k+1)%im.length;im[k].classList.add('on');c.textContent=im[k].dataset.c;},5000);})();

/* Réalisations : filtres par discipline, un projet peut porter plusieurs étiquettes */
(() => {
  const f = document.querySelector('[data-filtre]'); if (!f) return;
  const tl = [...document.querySelectorAll('.rl-g .nu')], g = document.querySelector('.rl-g');
  f.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return; const k = b.dataset.f;
    f.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    tl.forEach((t, i) => { const on = !k || t.dataset.t.split(' ').includes(k); t.hidden = !on; if (on) { t.classList.remove('in'); void t.offsetWidth; t.classList.add('in'); } });
    if (g) { g.scrollLeft = 0; g.dispatchEvent(new Event('scroll')); }
    const d = g && g.nextElementSibling; if (d && d.classList.contains('dots')) { const n = tl.filter(t => !t.hidden).length; d.innerHTML = '<i></i>'.repeat(n); g.dispatchEvent(new Event('scroll')); }
  });
})();
/* « Voir plus » : un nuancier de plus de deux lignes (quatre cartes sur mobile) se replie, un bouton l'ouvre */
(() => {
  const mob = matchMedia('(max-width:600px)');
  document.querySelectorAll('.pk-g').forEach(g => {
    const cartes = [...g.children], n = cartes.length;
    if (n <= 4) return;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'bt pk-plus';
    b.innerHTML = 'Voir plus <span class="ar"><svg class="i"><use href="#ar"/></svg></span>';
    g.after(b);
    const maj = () => {
      const lim = mob.matches ? 4 : 10, ouvert = g.classList.contains('ouvert');
      cartes.forEach((c, i) => { c.hidden = !ouvert && i >= lim; });
      b.hidden = ouvert || n <= lim;
    };
    b.addEventListener('click', () => { g.classList.add('ouvert'); maj(); const c = cartes[mob.matches ? 4 : 10]; if (c) c.querySelector('a,[tabindex]')?.focus?.({ preventScroll: true }); });
    mob.addEventListener('change', maj); maj();
  });
})();

/* mouvement des fonds : les filigranes suivent le défilement ; « Studio ES » défile dans la feuille Contact */
(() => {
  const fg = [...document.querySelectorAll('.fg,.fg-m')]; if (!fg.length) return;
  const reduit = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const vus = new Set();
  fg.forEach(f => { const s = f.closest('.feuille,.mh,section'); if (!s) return; f._s = s;
    if (f.classList.contains('fg') && s.classList.contains('ct-f')) { const pose = () => f.style.setProperty('--lw', f.offsetWidth + 'px'); pose(); f.classList.add('dfl'); if (document.fonts && document.fonts.ready) document.fonts.ready.then(pose); addEventListener('resize', pose); } });
  if (!('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(es => es.forEach(e => { e.target.classList.toggle('vu', e.isIntersecting); fg.forEach(f => { if (f._s === e.target) e.isIntersecting ? vus.add(f) : vus.delete(f); }); maj(); }), { rootMargin: '80px' });
  new Set(fg.map(f => f._s).filter(Boolean)).forEach(s => io.observe(s));
  let att = false;
  const maj = () => { if (att || reduit) return; att = true; requestAnimationFrame(() => { att = false; const H = innerHeight;
    vus.forEach(f => { if (f.classList.contains('dfl')) return; const r = f._s.getBoundingClientRect(); const p = Math.max(-1, Math.min(1, (r.top + r.height / 2 - H / 2) / (H / 2 + r.height / 2))); f.style.setProperty('--px', (-p).toFixed(3)); }); }); };
  addEventListener('scroll', maj, { passive: true }); addEventListener('resize', maj);
})();
