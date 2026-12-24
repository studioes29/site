/* Studio ES : bloc Contact, la carte à remplir (accueil et pages internes).
   Elle s'appuie sur le formulaire de message du site (#ecrire) : mêmes contrôles, même envoi. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const sec = $('#contact'), src = $('#ecrire');
  if (!sec || !src || $('.cc', sec)) return;

  // la fenêtre sombre est découpée par les deux encoches (nom en bas à gauche, délai en haut à droite)
  const chemin = (W, H, r, g, d) => {
    const A = (x, y, s, q = r) => `A${q.toFixed(2)} ${q.toFixed(2)} 0 0 ${s} ${x.toFixed(2)} ${y.toFixed(2)}`;
    const ok = n => n && n.w > 2 * r && n.h > 2 * r;
    let p = `M0 ${r}` + A(r, 0, 1);
    if (ok(d)) p += `H${(W - d.w - r).toFixed(2)}` + A(W - d.w, r, 1) + `V${(d.h - r).toFixed(2)}` + A(W - d.w + r, d.h, 0) + `H${(W - r).toFixed(2)}` + A(W, d.h + r, 1);
    else p += `H${W - r}` + A(W, r, 1);
    if (ok(g)) { const q = Math.max(1, Math.min(r, (W - g.w) / 2));
      p += `V${(H - q).toFixed(2)}` + A(W - q, H, 1, q) + `H${(g.w + q).toFixed(2)}` + A(g.w, H - q, 1, q) + `V${(H - g.h + r).toFixed(2)}` + A(g.w - r, H - g.h, 0) + `H${r}` + A(0, H - g.h - r, 1); }
    else p += `V${(H - r).toFixed(2)}` + A(W - r, H, 1) + `H${r}` + A(0, H - r, 1);
    return `path('${p}Z')`;
  };
  const decoupe = c => {
    const fen = $(':scope > .cc-w', c), lg = $(':scope > .lab', c), ld = $(':scope > .lab-d', c); if (!fen) return;
    const W = fen.offsetWidth, H = fen.offsetHeight, f = fen.offsetLeft, r = parseFloat(getComputedStyle(c.closest('.cc')).getPropertyValue('--r')) || 16;
    if (!W || !H) return;
    const t = el => el && { w: el.offsetWidth - f, h: el.offsetHeight - f };
    fen.style.clipPath = chemin(W, H, r, t(lg), t(ld));
  };

  const M = ['Photographie', 'Culture', 'Sites', 'Outils'];
  const BES = { Photographie: ['Un concert ou une soirée', 'Une journée ou un festival'],
    Culture: ['Brochure de saison', 'Déclinaisons de la saison', 'Photographie de scène'],
    Sites: ['Site vitrine', 'Site sur mesure'], Outils: ['Un outil', 'Un outil sur mesure', 'Audit de vos services'] };
  const QUAND = ['Dès que possible', 'Dans le mois', 'Dans le trimestre', 'Je me renseigne'];
  const ETAPES = [['Votre projet', 'Pour quel métier'], ['Votre projet', 'Ce qu’il vous\u00a0faut'], ['Votre projet', 'Pour quand'], ['Facultatif', 'Un mot sur le\u00a0projet'], ['Pour finir', 'Vos coordonnées']];
  const pas = (l, multi) => `<span class="cc-m${multi ? '' : ' un'}" role="group">${l.map(m => `<button type="button" aria-pressed="false">${m}</button>`).join('')}</span>`;
  const f = document.createElement('form'); f.className = 'cc'; f.noValidate = true; f.setAttribute('aria-label', 'Écrire au studio');
  f.innerHTML = `<div class="cc-i"><div class="cc-r"><span class="cc-f">
      <span class="cc-w"><span class="cc-hd"><span class="cc-p" aria-hidden="true">${ETAPES.map(() => '<i></i>').join('')}</span><button type="button" class="cc-ret">← Retour</button></span>
      <span class="cc-e" data-e="0"><small class="cc-q">Plusieurs choix possibles</small>${pas(M, 1)}</span>
      <span class="cc-e" data-e="1" hidden><small class="cc-q">Plusieurs choix possibles</small><span class="cc-bes"></span></span>
      <span class="cc-e" data-e="2" hidden><small class="cc-q cc-co" hidden></small>${pas(QUAND, 0)}<span class="cc-ou" hidden><label>La date<input type="date" data-date></label><label>Le lieu<input type="text" data-lieu placeholder="Ville, salle ou site" autocomplete="off"></label><small class="cc-q">Date encore ouverte ? Laissez vide.</small></span></span>
      <span class="cc-e" data-e="3" hidden><textarea name="message" placeholder="Une date, un lieu, un lien, ce qui vous semble utile" aria-label="Un mot sur le projet"></textarea></span>
      <span class="cc-e cc-l" data-e="4" hidden><input name="nom" type="text" autocomplete="name" placeholder="Votre nom ou votre structure" aria-label="Nom ou structure" required><input name="email" type="email" autocomplete="email" placeholder="Votre e-mail" aria-label="E-mail" required><input name="tel" type="tel" autocomplete="tel" placeholder="Téléphone (facultatif)" aria-label="Téléphone (facultatif)"></span>
      <small class="cc-err" role="alert" hidden></small></span>
      <span class="lab"><small></small><b></b></span>
      <span class="lab-d"><small>Étape</small><em>1 sur 5</em></span>
      <button type="submit" class="cc-b" aria-label="Étape suivante"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
    </span><span class="cc-d" aria-hidden="true"><b>Bien reçu</b><span>Réponse sous 48&nbsp;heures.</span></span></div></div>`;
  let n = 0, comme = '';  // comme : le projet dont le visiteur est parti, s'il a cliqué sur « Demander un projet similaire »
  const choix = e => $$(`.cc-e[data-e="${e}"] [aria-pressed=true]`, f).map(x => x.textContent);
  const err = $('.cc-err', f);
  // un reportage se cale sur une date et un lieu, pas sur un délai
  const photo = () => { const m = choix(0); return m.length === 1 && m[0] === 'Photographie'; }, jour = v => v.split('-').reverse().join('/');
  const montre = k => { n = k; err.hidden = true;
    if (k === 2) { const p = photo(); $('.cc-ou', f).hidden = !p; $('.cc-e[data-e="2"] .cc-m', f).hidden = p; $('[data-date]', f).min = new Date().toLocaleDateString('sv-SE'); }
    if (k === 1) { const sel = choix(0), l = [...new Set(sel.flatMap(m => BES[m]))].concat('Autre chose'), old = choix(1);
      $('.cc-bes', f).innerHTML = pas(l, 1); $$('.cc-bes button', f).forEach(x => { if (old.includes(x.textContent)) x.setAttribute('aria-pressed', 'true'); }); }
    $$('.cc-e', f).forEach(e => e.hidden = +e.dataset.e !== k);
    $$('.cc-p i', f).forEach((i, j) => i.classList.toggle('on', j <= k));
    $('.cc-ret', f).style.visibility = k ? 'visible' : 'hidden';
    $('.lab small', f).textContent = ETAPES[k][0]; $('.lab b', f).textContent = k === 2 && photo() ? 'Quand et où' : ETAPES[k][1];
    $('.lab-d em', f).textContent = `${k + 1} sur ${ETAPES.length}`;
    $('.cc-b', f).setAttribute('aria-label', k === ETAPES.length - 1 ? 'Envoyer' : 'Étape suivante'); };
  f.addEventListener('click', e => { const x = e.target.closest('.cc-m button'); if (!x) return;
    const g = x.parentElement;
    if (g.classList.contains('un')) { $$('button', g).forEach(y => y.setAttribute('aria-pressed', 'false')); x.setAttribute('aria-pressed', 'true'); setTimeout(() => n === 2 && montre(3), 250); }
    else x.setAttribute('aria-pressed', x.getAttribute('aria-pressed') !== 'true'); err.hidden = true; });
  $('.cc-ret', f).addEventListener('click', () => n && montre(n - 1));
  montre(0);
  // composition : titre, coordonnées et appel à gauche ; la carte, en grand, à droite (dessous sur mobile)
  const liens = $$('.dir a, .coord a', sec), calSrc = $('[data-cal], a[href*="cal.com"]', sec);
  const col = document.createElement('div'); col.className = 'cc-a';
  const ul = document.createElement('ul'); ul.className = 'cc-co';
  liens.forEach(a => { const li = document.createElement('li'), n = document.createElement('a'); n.href = a.getAttribute('href'); if (a.target) { n.target = a.target; n.rel = 'noopener'; } n.textContent = a.textContent.trim(); li.appendChild(n); ul.appendChild(li); });
  col.appendChild(ul);
  const cal = document.createElement('a'); cal.className = 'cc-cal'; cal.href = 'https://cal.com/studioes/30min'; cal.target = '_blank'; cal.rel = 'noopener'; cal.textContent = 'Réserver un appel';
  if (calSrc && calSrc.hasAttribute('data-cal')) cal.setAttribute('data-cal', '');  // pages internes : le calendrier s'ouvre dans la page
  col.appendChild(cal);

  const w = $('.w', sec);
  if (w) {  // page interne
    const t = $('.qui', w); if (t) t.classList.add('cx-t');
    $$('.ct, .dir', w).forEach(e => e.remove());
    w.classList.add('cx'); w.append(col, f);
  } else {  // accueil
    const box = document.createElement('div'); box.className = 'cx';
    const t = $('.tete', sec); if (t) { t.classList.add('cx-t'); box.appendChild(t); }
    $$('.choix, .coord', sec).forEach(e => e.remove());
    box.append(col, f); sec.appendChild(box);
  }

  let attente = false;
  const faute = t => { err.textContent = t; err.hidden = false; };
  f.addEventListener('submit', e => { e.preventDefault();
    if (n < 3 && !choix(n).length && !(n === 2 && photo())) return faute(n === 2 ? 'Choisissez un délai.' : 'Choisissez au moins une réponse.');
    if (n < ETAPES.length - 1) return montre(n + 1);
    const d = Object.fromEntries(new FormData(f));
    if (!d.nom || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email || '')) { const z = f.elements[d.nom ? 'email' : 'nom']; if (z) z.focus({ preventScroll: true }); return faute(!d.nom ? 'Indiquez votre nom.' : 'Indiquez une adresse e-mail valide.'); }
    const dt = $('[data-date]', f).value, li = $('[data-lieu]', f).value.trim().replace(/\.+$/, '');
    src.nom.value = d.nom; src.email.value = d.email; if (src.tel) src.tel.value = d.tel || '';
    src.message.value = (comme ? 'Projet vu : ' + comme.replace(/\.$/, '') + '.\n' : '') + 'Métier : ' + choix(0).join(', ') + '.\nBesoins : ' + choix(1).join(', ') + '.' + (photo() ? (dt ? '\nDate : ' + jour(dt) + '.' : '') + (li ? '\nLieu : ' + li + '.' : '') : '\nDélai : ' + choix(2).join('') + '.') + (d.message ? '\n\n' + d.message : '');
    attente = true; src.requestSubmit(); setTimeout(() => { attente = false; }, 15000); });
  // envoi réussi : le formulaire du site se vide, la carte se retourne (le message de confirmation habituel est masqué, la carte le dit déjà)
  src.addEventListener('reset', () => { if (!attente) return; attente = false;
    const h = document.documentElement; h.classList.add('cc-ok'); setTimeout(() => h.classList.remove('cc-ok'), 4500);
    comme = ''; $('.cc-co', f).hidden = true; f.reset(); $$('.cc-m button', f).forEach(b => b.setAttribute('aria-pressed', 'false')); setTimeout(() => montre(0), 1200);
    f.classList.add('envoyee'); setTimeout(() => f.classList.remove('envoyee'), 9000); });

  // fin d'un projet : la carte de contact s'ouvre déjà remplie (métier et besoin), à l'étape « Pour quand » ; « Retour » permet de tout changer
  $$('[data-comme]').forEach(b => b.addEventListener('click', () => {
    const [m, q, p] = b.dataset.comme.split('|'); comme = p;
    const coche = (e, t) => $$(`.cc-e[data-e="${e}"] .cc-m button`, f).forEach(x => x.setAttribute('aria-pressed', String(x.textContent === t)));
    const r = $('.cc-co', f); r.textContent = `Comme ${p} : ${q.charAt(0).toLowerCase() + q.slice(1)}`; r.hidden = false;
    coche(0, m); $('.cc-bes', f).innerHTML = ''; montre(1); coche(1, q); montre(2);
    f.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
    setTimeout(() => { const c = $('.cc-e[data-e="2"] button', f); if (c) c.focus({ preventScroll: true }); }, 900); }));

  const face = $('.cc-f', f); decoupe(face);
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(() => decoupe(face)); [face, $('.lab', face), $('.lab-d', face)].forEach(x => ro.observe(x)); }
  if (document.fonts) document.fonts.ready.then(() => decoupe(face));

  // sur mobile, la pastille de menu s'efface quand elle recouvrirait la flèche de la carte
  const bulle = $('.bulle'), fl = $('.cc-b', f);
  if (bulle && fl) { let tic = 0;
    const sous = () => { tic = 0; const a = fl.getBoundingClientRect(), b = bulle.getBoundingClientRect(), g = 10;
      bulle.classList.toggle('sous-carte', b.width > 0 && a.width > 0 && a.right + g > b.left && a.left - g < b.right && a.bottom + g > b.top && a.top - g < b.bottom); };
    const dem = () => { if (!tic) tic = requestAnimationFrame(sous); };
    addEventListener('scroll', dem, { passive: true }); addEventListener('resize', dem, { passive: true }); f.addEventListener('focusin', dem); sous(); }
})();
