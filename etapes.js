/* Studio ES : la feuille « Demander un devis » / « Écrire un message » avance par étapes, comme la carte de contact.
   Le formulaire #ecrire et son envoi (app.js) restent les mêmes : seules la présentation et la vérification des champs changent. */
(() => {
  const sh = document.getElementById('shM'), f = document.getElementById('ecrire');
  if (!sh || !f || f.dataset.et) return; f.dataset.et = '1';
  const $ = (s, r = f) => r.querySelector(s), $$ = (s, r = f) => [...r.querySelectorAll(s)];
  const lab = n => $(`[name=${n}]`).closest('label');
  const QUAND = ['Dès que possible', 'Dans le mois', 'Dans le trimestre', 'Je me renseigne'];
  const el = (h) => { const d = document.createElement('div'); d.innerHTML = h; return d.firstElementChild; };
  const tete = el('<div class="et-h"><span class="et-p" aria-hidden="true"></span><span class="et-n" aria-live="polite"></span></div>');
  const e1 = el(`<div class="et" data-et="demande"><p class="et-t">Votre demande</p><div class="et-r"></div><p class="et-t">Pour quand</p><div class="et-c" role="group" aria-label="Pour quand">${QUAND.map(q => `<button type="button" aria-pressed="false">${q}</button>`).join('')}</div><div class="et-d" hidden><label>La date<input type="date" data-date aria-label="La date"></label><label>Le lieu<input type="text" data-lieu placeholder="Ville, salle ou site" autocomplete="off"></label><small>Date encore ouverte ? Laissez vide.</small></div></div>`);
  // un reportage se cale sur une date et un lieu, pas sur un délai
  const PHOTO = /soir[ée]e|journ[ée]e|festival|concert|reportage/i, estPhoto = t => PHOTO.test(t) && !/saison|brochure|déclinaison|site |outil|audit/i.test(t);
  let photo = false; const jour = v => v.split('-').reverse().join('/');
  const e2 = el('<div class="et" data-et="mot"></div>'), e3 = el('<div class="et" data-et="vous"></div>');
  e2.append(lab('message')); e3.append(lab('nom'), lab('email'), lab('tel'));
  const pied = $('.ok'), envoyer = $('button[type=submit]', pied), note = $('small', pied);
  const ret = el('<button type="button" class="et-ret">← Retour</button>'), suite = el('<button type="button" class="bt et-s">Continuer <span class="ar"><svg class="i"><use href="#ar"/></svg></span></button>');
  pied.prepend(ret); pied.insertBefore(suite, envoyer);
  f.prepend(tete, e1, e2, e3);
  const msg = $('[name=message]'), labMsg = msg.closest('label');
  let etapes = [], k = 0, recap = '';
  const erreur = (champ, t) => { const l = champ.closest('label'); let s = $('.et-err', l);
    if (!t) { if (s) s.remove(); champ.removeAttribute('aria-invalid'); champ.removeAttribute('aria-describedby'); return; }
    if (!s) { s = document.createElement('small'); s.className = 'et-err'; s.id = 'err-' + champ.name; s.setAttribute('role', 'alert'); l.appendChild(s); }
    s.textContent = t; champ.setAttribute('aria-invalid', 'true'); champ.setAttribute('aria-describedby', s.id); };
  const montre = (n, focus) => { k = Math.max(0, Math.min(n, etapes.length - 1));
    [e1, e2, e3].forEach(e => e.hidden = e !== etapes[k]);
    $('.et-p', tete).innerHTML = etapes.map((_, i) => `<i${i <= k ? ' class="on"' : ''}></i>`).join('');
    $('.et-n', tete).textContent = `Étape ${k + 1} sur ${etapes.length}`;
    const fin = k === etapes.length - 1;
    ret.hidden = !k; suite.hidden = fin; envoyer.hidden = !fin; note.hidden = !fin || k > 0 && innerWidth < 420;
    if (focus) { const c = $('input:not([type=hidden]):not([name=_honey]), textarea, .et-c button', etapes[k]); if (c) setTimeout(() => c.focus({ preventScroll: true }), 60); } };
  const prepare = () => {
    $$('.et-err').forEach(s => s.remove()); $$('[aria-invalid]').forEach(c => c.removeAttribute('aria-invalid'));
    recap = msg.dataset.auto && msg.value === msg.dataset.auto ? msg.value.trim() : '';
    if (recap) { $('.et-r', e1).textContent = recap; msg.value = ''; labMsg.firstChild.nodeValue = 'Un mot sur le projet (facultatif)'; msg.placeholder = 'Une date, un lieu, un lien, ce qui vous semble utile'; etapes = [e1, e2, e3]; }
    else { labMsg.firstChild.nodeValue = 'Votre projet'; msg.placeholder = ''; etapes = [e2, e3]; }
    $$('.et-c button', e1).forEach(b => b.setAttribute('aria-pressed', 'false'));
    photo = estPhoto(recap); $('.et-d', e1).hidden = !photo; $('.et-c', e1).hidden = photo; $$('.et-t', e1)[1].textContent = photo ? 'Quand et où' : 'Pour quand';
    $$('.et-d input', e1).forEach(i => { i.value = ''; }); $('[data-date]', e1).min = new Date().toLocaleDateString('sv-SE');
    if (photo) msg.placeholder = 'Les horaires, les artistes, ce qui compte pour vous';
    if (recap && location.pathname.includes('/outils/')) { labMsg.firstChild.nodeValue = 'Ce que vous voulez simplifier'; msg.placeholder = 'Ce qui vous prend du temps, qui l’utilisera, ce que vous utilisez aujourd’hui'; }
    montre(0, true); };
  // à chaque ouverture de la feuille
  new MutationObserver(() => { const on = sh.classList.contains('on'); if (on && !sh.dataset.vu) { sh.dataset.vu = '1'; setTimeout(prepare, 0); } else if (!on) delete sh.dataset.vu; }).observe(sh, { attributes: true, attributeFilter: ['class'] });
  e1.addEventListener('click', e => { const b = e.target.closest('.et-c button'); if (!b) return;
    $$('.et-c button', e1).forEach(x => x.setAttribute('aria-pressed', String(x === b && b.getAttribute('aria-pressed') !== 'true'))); });
  const valide = () => { const e = etapes[k]; let ok = true, premier = null;
    const test = (c, cond, t) => { erreur(c, cond ? '' : t); if (!cond) { ok = false; premier = premier || c; } };
    if (e === e2 && !recap) test(msg, msg.value.trim().length > 0, 'Décrivez votre projet en quelques mots.');
    if (e === e3) { test(f.nom, f.nom.value.trim().length > 0, 'Indiquez votre nom ou celui de votre structure.'); test(f.email, /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email.value.trim()), f.email.value.trim() ? 'Cette adresse semble incomplète (exemple : nom@domaine.fr).' : 'Indiquez votre adresse e-mail.'); }
    if (premier) premier.focus({ preventScroll: true }); return ok; };
  suite.addEventListener('click', () => { if (valide()) montre(k + 1, true); });
  ret.addEventListener('click', () => montre(k - 1, true));
  f.addEventListener('input', e => { if (e.target.getAttribute && e.target.getAttribute('aria-invalid')) erreur(e.target, ''); });
  f.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && k < etapes.length - 1) { e.preventDefault(); suite.click(); } });
  // envoi : vérification sous les champs, puis le message réunit le récapitulatif, le délai et le mot du visiteur
  f.addEventListener('submit', e => {
    if (!sh.classList.contains('on') || !etapes.length) return;  // envoi lancé par la carte de contact : rien à faire ici
    if (k < etapes.length - 1 || !valide()) { e.preventDefault(); e.stopImmediatePropagation(); if (k < etapes.length - 1 && valide()) montre(k + 1, true); return; }
    if (recap) { const q = $('.et-c [aria-pressed=true]', e1), mot = msg.value.trim(), dt = $('[data-date]', e1).value, li = $('[data-lieu]', e1).value.trim().replace(/\.+$/, '');
      msg.value = recap + (q && !photo ? '\nDélai : ' + q.textContent + '.' : '') + (photo && dt ? '\nDate : ' + jour(dt) + '.' : '') + (photo && li ? '\nLieu : ' + li + '.' : '') + (mot ? '\n\n' + mot : '');
      setTimeout(() => { if (msg.value) msg.value = mot; }, 0); }
  }, true);
})();
