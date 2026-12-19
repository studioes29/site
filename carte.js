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
  const f = document.createElement('form'); f.className = 'cc'; f.noValidate = true; f.setAttribute('aria-label', 'Écrire au studio');
  f.innerHTML = `<div class="cc-i"><div class="cc-r"><span class="cc-f">
      <span class="cc-w"><span class="cc-m" role="group" aria-label="Votre projet concerne">${M.map(m => `<button type="button" aria-pressed="false">${m}</button>`).join('')}</span>
      <textarea name="message" placeholder="Votre projet, en quelques lignes" aria-label="Votre projet" required></textarea>
      <span class="cc-l"><input name="email" type="email" autocomplete="email" placeholder="Votre e-mail" aria-label="E-mail" required><input name="tel" type="tel" autocomplete="tel" placeholder="Téléphone (facultatif)" aria-label="Téléphone"></span></span>
      <span class="lab"><input name="nom" type="text" autocomplete="name" placeholder="Votre nom" aria-label="Nom ou structure" required></span>
      <span class="lab-d"><small>Réponse</small><em>sous 48&nbsp;h</em></span>
      <button type="submit" class="cc-b" aria-label="Envoyer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
    </span><span class="cc-d" aria-hidden="true"><b>Bien reçu</b><span>Réponse sous 48&nbsp;heures.</span></span></div></div>`;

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

  $$('.cc-m button', f).forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true')));
  let attente = false;
  f.addEventListener('submit', e => { e.preventDefault();
    const d = Object.fromEntries(new FormData(f)), m = $$('.cc-m [aria-pressed=true]', f).map(b => b.textContent);
    src.nom.value = d.nom || ''; src.email.value = d.email || ''; if (src.tel) src.tel.value = d.tel || '';
    src.message.value = (m.length && d.message ? 'Projet : ' + m.join(', ') + '.\n\n' : '') + (d.message || '');
    attente = true; src.requestSubmit(); setTimeout(() => { attente = false; }, 15000); });
  // envoi réussi : le formulaire du site se vide, la carte se retourne (le message de confirmation habituel est masqué, la carte le dit déjà)
  src.addEventListener('reset', () => { if (!attente) return; attente = false;
    const h = document.documentElement; h.classList.add('cc-ok'); setTimeout(() => h.classList.remove('cc-ok'), 4500);
    f.reset(); $$('.cc-m button', f).forEach(b => b.setAttribute('aria-pressed', 'false'));
    f.classList.add('envoyee'); setTimeout(() => f.classList.remove('envoyee'), 9000); });

  const face = $('.cc-f', f); decoupe(face);
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(() => decoupe(face)); [face, $('.lab', face), $('.lab-d', face)].forEach(x => ro.observe(x)); }
  if (document.fonts) document.fonts.ready.then(() => decoupe(face));
})();
