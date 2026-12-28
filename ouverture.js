/* Ouverture de la page Photographie. La photo est le triptyque de Gaël Faye, intact : seule la fumée bouge, lentement, et s'écarte au passage de la souris.
   Les silhouettes ne bougent jamais (triptyque-m.webp donne la distance à la silhouette la plus proche). À l'arrivée, les trois volets s'allument l'un après l'autre.
   Quand l'écran est trop étroit pour tout montrer, le cadre glisse d'un volet à l'autre ; au doigt, on le mène soi-même. */
(() => {
  const s = document.querySelector('#ouv'); if (!s) return;
  const ph = s.querySelector('.ov-ph'), img = ph.querySelector('img'), nom = s.querySelector('.ov-n');
  const calme = matchMedia('(prefers-reduced-motion:reduce)').matches, RAP = 2.4, VOL = [.165, .5, .833];
  // encoche
  const decoupe = () => { const W = ph.clientWidth, H = ph.clientHeight, r = 22, w = nom.offsetWidth, h = nom.offsetHeight, a = (x, y, k) => `A${r} ${r} 0 0 ${k} ${x} ${y}`;
    ph.style.clipPath = `path('M0 0H${W}V${H - h - r}${a(W - r, H - h, 1)}H${W - w + r}${a(W - w, H - h + r, 0)}V${H - r}${a(W - w - r, H, 1)}H${r}${a(0, H - r, 1)}Z')`; };
  // cadrage : o = bord gauche visible, de 0 à 1 - v ; v = part visible de la largeur
  let v = 1, o = 0, cible = null, pris = null, repos = 0, vol = 0, vus = true;
  const borne = x => Math.max(0, Math.min(1 - v, x));
  const cadre = i => borne(VOL[i] - v / 2);
  const mesure = () => { const R = ph.clientWidth / ph.clientHeight; v = Math.min(1, R / RAP); const large = v > .8; ph.classList.toggle('glisse', !large);
    o = large ? (1 - v) / 2 : cadre(vol); cible = null; decoupe(); img.style.objectPosition = `${v < 1 ? o / (1 - v) * 100 : 50}% 50%`; taille(); };
  let g, cv, U = {}, taille = () => {};
  const mou = { x: -9, y: -9, vx: 0, vy: 0, px: 0, py: 0, t: 0 };
  const V = 'attribute vec2 a;varying vec2 q;void main(){q=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  const F = `precision highp float;varying vec2 q;uniform sampler2D I,M;uniform vec4 C;uniform float T;uniform vec3 L;uniform vec4 P;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float b(vec2 p){return n(p)*.62+n(p*2.1+7.)*.38;}
void main(){vec2 u=C.xy+q*C.zw,p=vec2(u.x*2.4,u.y);
  float d=texture2D(M,u).r*.15;                       // distance à la silhouette, en hauteurs d'image
  float e=.02;vec2 z=p*2.6+vec2(0.,T*.05);float c=b(z);vec2 f=vec2(b(z+vec2(0,e))-c,-(b(z+vec2(e,0))-c))/e;f=f*.13+vec2(.012,-.085);
  vec2 k=(p-P.xy);f+=P.zw*exp(-dot(k,k)/.035);
  float l=length(f)+1e-5,mx=max(0.,d-.004)*.95;f*=min(1.,mx/l);      // jamais plus loin que la moitié du chemin vers la silhouette
  vec2 r=vec2(1./2.4,1.);float a1=fract(T*.10),a2=fract(a1+.5),w=abs(a1*2.-1.);
  vec3 A=texture2D(I,u-f*r*(a1-.5)).rgb,B=texture2D(I,u-f*r*(a2-.5)).rgb,O=texture2D(I,u).rgb;
  vec3 m=mix(A,B,w);m=mix(O,m,smoothstep(0.,.02,d));
  vec3 y=vec3(exp(-pow((u.x-.165)/.17,2.)),exp(-pow((u.x-.5)/.17,2.)),exp(-pow((u.x-.833)/.17,2.)));y/=y.x+y.y+y.z;
  float g=dot(y,L);m=pow(m,vec3(1.+2.6*(1.-min(g,1.))))*g;
  gl_FragColor=vec4(m,1.);}`;
  const charge = src => new Promise((ok, non) => { const i = new Image(); i.onload = () => ok(i); i.onerror = non; i.src = src; });
  const lance = async () => {
    const [A, B] = await Promise.all([charge(img.currentSrc || img.src), charge(ph.dataset.m)]);
    cv = document.createElement('canvas'); cv.setAttribute('aria-hidden', 'true'); g = cv.getContext('webgl', { alpha: false, antialias: false }); if (!g) return;
    const S = (t, x) => { const k = g.createShader(t); g.shaderSource(k, x); g.compileShader(k); if (!g.getShaderParameter(k, g.COMPILE_STATUS)) throw g.getShaderInfoLog(k); return k; };
    const p = g.createProgram(); g.attachShader(p, S(g.VERTEX_SHADER, V)); g.attachShader(p, S(g.FRAGMENT_SHADER, F)); g.linkProgram(p); g.useProgram(p);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(p, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(p, 'a'), 2, g.FLOAT, false, 0, 0);
    ['I', 'M', 'C', 'T', 'L', 'P'].forEach(k => U[k] = g.getUniformLocation(p, k));
    [A, B].forEach((im, k) => { g.activeTexture(g.TEXTURE0 + k); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, im); [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]].forEach(x => g.texParameteri(g.TEXTURE_2D, ...x)); });
    g.uniform1i(U.I, 0); g.uniform1i(U.M, 1); ph.appendChild(cv);
    taille = () => { const D = Math.min(1.75, devicePixelRatio || 1), W = Math.round(ph.clientWidth * D), H = Math.round(ph.clientHeight * D); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; g.viewport(0, 0, W, H); } };
    let perdu = false; cv.addEventListener('webglcontextlost', () => { perdu = true; s.classList.remove('gl'); });
    taille(); s.classList.add('gl');
    let t0 = 0, av = 0, temps = 0; const sort = x => 1 - Math.pow(1 - x, 3);
    const lum = (t, i) => { const x = Math.max(0, Math.min(1, (t - .25 - i * .42) / 1.1)); return sort(x) * (1 + .22 * Math.sin(Math.PI * x)); };
    const tour = t => { if (perdu) return; requestAnimationFrame(tour); if (!vus) { av = 0; return; }
      const dt = Math.min(.05, av ? (t - av) / 1000 : 0); av = t; temps += dt; if (!t0) t0 = 1;
      if (v <= .8 && !pris) { if (cible) { cible.k = Math.min(1, cible.k + dt / cible.d); const e = cible.k < .5 ? 4 * cible.k ** 3 : 1 - Math.pow(-2 * cible.k + 2, 3) / 2; o = cible.a + (cible.b - cible.a) * e; if (cible.k >= 1) { cible = null; repos = temps + 3; } }
        else if (temps > Math.max(repos, 3)) { vol = (vol + 1) % 3; va(vol, vol ? 2.4 : 3.2); } }
      const am = Math.pow(.12, dt); mou.vx *= am; mou.vy *= am;
      const h = v < 1 ? 1 : (ph.clientHeight / ph.clientWidth) * RAP, y = (1 - h) * .5;
      g.uniform4f(U.C, o, y, v, h); g.uniform1f(U.T, temps + 3); g.uniform3f(U.L, lum(temps, 0), lum(temps, 1), lum(temps, 2)); g.uniform4f(U.P, mou.x, mou.y, mou.vx, mou.vy); g.drawArrays(g.TRIANGLES, 0, 3); };
    requestAnimationFrame(tour);
  };
  const va = (i, d) => { vol = i; cible = { a: o, b: cadre(i), k: 0, d }; };
  // la souris écarte la fumée
  ph.addEventListener('pointermove', e => { const r = ph.getBoundingClientRect(), x = (o + (e.clientX - r.left) / r.width * v) * RAP, y = (e.clientY - r.top) / r.height;
    if (pris) { o = borne(pris.o - (e.clientX - pris.x) / r.width * v); pris.d = e.clientX - pris.x; return; }
    if (e.pointerType !== 'mouse') return; const c = z => Math.max(-.16, Math.min(.16, z));
    if (mou.x > -5) { mou.vx = c(mou.vx + (x - mou.x) * .55); mou.vy = c(mou.vy + (y - mou.y) * .55); } mou.x = x; mou.y = y; });
  ph.addEventListener('pointerleave', () => { if (!pris) mou.x = -9; });
  ph.addEventListener('pointerdown', e => { if (v > .8) return; pris = { x: e.clientX, o, d: 0 }; cible = null; try { ph.setPointerCapture(e.pointerId); } catch (_) {} });
  const lache = () => { if (!pris) return; const d = pris.d; pris = null; const c = o + v / 2; let i = VOL.reduce((m, x, k) => Math.abs(x - c) < Math.abs(VOL[m] - c) ? k : m, 0); if (i === vol && Math.abs(d) > 40) i = Math.max(0, Math.min(2, vol - Math.sign(d))); va(i, .7); };
  ph.addEventListener('pointerup', lache); ph.addEventListener('pointercancel', lache);
  new IntersectionObserver(e => { vus = e[0].isIntersecting; }).observe(ph);
  new ResizeObserver(mesure).observe(ph); mesure(); document.fonts && document.fonts.ready.then(decoupe);
  if (!calme) lance().catch(() => s.classList.remove('gl'));
})();
