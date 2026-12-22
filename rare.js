/* Cartes rares : la carte oscille doucement, comme tenue en main sous une lampe, et le reflet glisse dessus selon son inclinaison.
   À la souris, c'est le pointeur qui incline la carte. Sur mobile, le doigt posé sur la carte la fait pivoter (même pendant le défilement),
   le défilement de la page déplace la lumière, et l'inclinaison du téléphone aussi quand le navigateur la donne sans autorisation.
   Les cartes ajoutées plus tard (rangées redessinées) sont prises en compte. */
/* Métal nacré : un seul contexte WebGL hors écran dessine tour à tour le cadre de chaque carte visible, puis le recopie dans son canevas.
   Le métal est lisse mais jamais parfaitement plan (ondulation très légère), chanfreiné sur ses deux bords ; il reflète un studio aux teintes ivoire, rose, lilas et or. */
const Metal = (() => {
  let g, cv, P, U = {}, tex = null, pret = false;
  const V = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const F = `precision highp float;uniform vec2 S,T;uniform float D,B,R,O;uniform int M;uniform sampler2D N;uniform vec4 Q;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 env(float x){x=fract(x)*8.;vec3 c0=vec3(.62,.44,.32),c1=vec3(.60,.27,.36),c2=vec3(.21,.13,.38),c3=vec3(.10,.065,.20),c4=vec3(.42,.26,.55),c5=vec3(1.12,.90,.80),c6=vec3(.92,.66,.42),c7=vec3(.34,.17,.24);
  float f=fract(x);f=f*f*(3.-2.*f);int i=int(floor(x));
  if(i==0)return mix(c0,c1,f);if(i==1)return mix(c1,c2,f);if(i==2)return mix(c2,c3,f);if(i==3)return mix(c3,c4,f);if(i==4)return mix(c4,c5,f);if(i==5)return mix(c5,c6,f);if(i==6)return mix(c6,c7,f);return mix(c7,c0,f);}
float rr(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
void main(){vec2 p=vec2(gl_FragCoord.x,S.y*D-gl_FragCoord.y)/D-S*.5;vec2 w=vec2(n(p*.021+O),n(p*.021+O+40.))-.5;w=w*.10+(vec2(n(p*.11+O),n(p*.11+O+9.))-.5)*.022;
  vec2 b=vec2(0);float al,li=1.;
  if(M==0){float d=rr(p,S*.5,R),e=.6;vec2 gd=normalize(vec2(rr(p+vec2(e,0),S*.5,R)-rr(p-vec2(e,0),S*.5,R),rr(p+vec2(0,e),S*.5,R)-rr(p-vec2(0,e),S*.5,R))+1e-5);
    al=smoothstep(.5/D,-.5/D,d)*smoothstep(-B-.5/D,-B+.5/D,d);if(al<=0.)discard;
    float ex=smoothstep(-1.5,-.2,d),in_=smoothstep(-B+1.4,-B+.2,d);b=gd*(ex*.30-in_*.24);li=1.+dot(b,vec2(-.6,-.8))*1.9;}
  else{vec2 q=(p+S*.5-Q.xy)/Q.zw;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)discard;vec4 m=texture2D(N,q);al=m.b;if(al<.01)discard;b=(m.rg-.502)*.62;w*=.6;}
  vec2 r=2.*(T+w+b)+p/520.;float x=dot(r,vec2(.62,.78))*1.15+.12+O*.013;
  vec3 c=(env(x)*.6+env(x+.012)*.2+env(x-.012)*.2)*li;c=mix(c,vec3(dot(c,vec3(.3,.5,.2))),.10)*1.18+.035;c*=1.+(h(p*D)-.5)*.05;
  c=pow(min(c,vec3(1.15)),vec3(.4545));gl_FragColor=vec4(min(c,1.)*al,al);}`;
  try {
    cv = document.createElement('canvas'); g = cv.getContext('webgl', { premultipliedAlpha: true, preserveDrawingBuffer: true, antialias: false });
    const s = (t, x) => { const o = g.createShader(t); g.shaderSource(o, x); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw g.getShaderInfoLog(o); return o; };
    P = g.createProgram(); g.attachShader(P, s(g.VERTEX_SHADER, V)); g.attachShader(P, s(g.FRAGMENT_SHADER, F)); g.linkProgram(P); g.useProgram(P);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(P, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(P, 'a'), 2, g.FLOAT, false, 0, 0);
    ['S', 'T', 'D', 'B', 'R', 'O', 'M', 'N', 'Q'].forEach(k => U[k] = g.getUniformLocation(P, k)); g.enable(g.SCISSOR_TEST); pret = true;
    cv.addEventListener('webglcontextlost', () => { pret = false; document.querySelectorAll('.metal').forEach(e => e.classList.remove('metal')); });
  } catch (e) { pret = false; }
  const dess = (c, o) => {  // c : canevas de la carte ; o : largeur, hauteur, inclinaison, graine
    if (!pret) return false; const D = Math.min(2, devicePixelRatio || 1), W = Math.round(o.w * D), H = Math.round(o.h * D); if (!W || !H) return true;
    if (cv.width < W || cv.height < H) { cv.width = Math.max(cv.width, W); cv.height = Math.max(cv.height, H); }
    if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
    const x = c.getContext('2d'); g.viewport(0, 0, W, H);
    g.uniform2f(U.S, W / D, H / D); g.uniform2f(U.T, o.a, o.b); g.uniform1f(U.D, D); g.uniform1f(U.B, o.e || 5); g.uniform1f(U.R, o.r); g.uniform1f(U.O, o.g); g.uniform1i(U.M, o.m ? 1 : 0); if (o.m) g.uniform4f(U.Q, ...o.m);
    // cadre : seules les quatre bandes et leurs coins sont calculés
    const k = Math.ceil((o.r + 2) * D), Z = o.m ? [[0, 0, W, H]] : [[0, 0, W, k], [0, H - k, W, k], [0, k, Math.ceil(((o.e || 5) + 1) * D), H - 2 * k], [W - Math.ceil(((o.e || 5) + 1) * D), k, Math.ceil(((o.e || 5) + 1) * D), H - 2 * k]];
    x.clearRect(0, 0, W, H);
    Z.forEach(z => { g.scissor(...z); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.drawArrays(g.TRIANGLES, 0, 3); });
    Z.forEach(([a, b, l, h]) => { const y = H - b - h; x.drawImage(cv, a, cv.height - H + y, l, h, a, y, l, h); });
    return true;
  };
  const image = i => { if (!pret) return; tex = g.createTexture(); g.bindTexture(g.TEXTURE_2D, tex); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, i); ['WRAP_S', 'WRAP_T'].forEach(w => g.texParameteri(g.TEXTURE_2D, g['TEXTURE_' + w], g.CLAMP_TO_EDGE)); ['MIN_FILTER', 'MAG_FILTER'].forEach(w => g.texParameteri(g.TEXTURE_2D, g['TEXTURE_' + w], g.LINEAR)); };
  return { dess, image, ok: () => pret };
})();
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const C = new Map(); let n = 0;
  const io = calme ? null : new IntersectionObserver(es => es.forEach(e => { const c = C.get(e.target); if (c) c.vu = e.isIntersecting; }), { rootMargin: '80px' });
  const pos = (el, x, y) => { const r = el.getBoundingClientRect(); return { x: Math.min(1, Math.max(0, (x - r.left) / r.width)), y: Math.min(1, Math.max(0, (y - r.top) / r.height)) }; };
  const prends = el => {
    if (C.has(el)) return;
    const rf = document.createElement('i'); rf.className = 'reflet'; rf.setAttribute('aria-hidden', 'true'); el.appendChild(rf);
    let mc = null; if (Metal.ok()) { mc = document.createElement('canvas'); rf.appendChild(mc); el.classList.add('metal'); }
    const c = { vu: false, p: null, doigt: 0, a: 0, b: 0, ph: (n++) * 1.9, mc }; C.set(el, c);
    const fen = el.querySelector('.fen,.im');
    const verni = () => { const p = fen && fen.style.clipPath; if (p) el.style.setProperty('--verni', p); };  // vernis sélectif : la photo brille, le carton reste mat
    verni(); if (fen) new MutationObserver(verni).observe(fen, { attributes: true, attributeFilter: ['style'] });
    const mesure = () => { c.w = el.offsetWidth; c.h = el.offsetHeight; c.r = parseFloat(getComputedStyle(el).borderTopLeftRadius) || 22; if (mc) Metal.dess(mc, { w: c.w, h: c.h, r: c.r, a: c.a * .2, b: c.b * .16, g: c.ph }); };
    mesure(); new ResizeObserver(mesure).observe(el); if (calme) return;
    io.observe(el);
    el.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') c.p = pos(el, e.clientX, e.clientY); });
    el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') c.p = null; });
    // au doigt : événements tactiles passifs, ils continuent d'arriver pendant que la page ou la rangée défile
    const tient = e => { const t = e.touches[0]; if (t) { c.p = pos(el, t.clientX, t.clientY); c.doigt = 1; } };
    el.addEventListener('touchstart', tient, { passive: true }); el.addEventListener('touchmove', tient, { passive: true });
    const lache = () => { c.doigt = 0; setTimeout(() => { if (!c.doigt) c.p = null; }, 350); };
    el.addEventListener('touchend', lache, { passive: true }); el.addEventListener('touchcancel', lache, { passive: true });
  };
  // carte de contact : cadre en métal des deux côtés, et au dos le monogramme gravé à la dorure
  const mono = el => { const m = document.createElement('canvas'); m.className = 'mono-d'; m.setAttribute('aria-hidden', 'true'); el.prepend(m); const i = new Image();
    i.onload = () => { Metal.image(i); const c = C.get(el); if (c) { c.mono = m; Metal.dess(m, { w: 90, h: 210, r: 0, a: 0, b: 0, g: 2, m: [0, 0, 90, 210] }); } }; i.src = '/accueil/mono-dorure.png'; };
  const cherche = () => { document.querySelectorAll('.rare').forEach(prends); if (Metal.ok()) document.querySelectorAll('.cc-f,.cc-d').forEach(e => { if (!C.has(e)) { prends(e); if (e.classList.contains('cc-d')) mono(e); } }); C.forEach((c, el) => { if (!el.isConnected) { C.delete(el); if (io) io.unobserve(el); } }); };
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
  let img = 0;
  const pas = now => { img++; const peint = !tactile || img % 2;  // téléphone : le métal est redessiné une image sur deux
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
      if (peint && c.mc) Metal.dess(c.mc, { w: c.w, h: c.h, r: c.r, a: c.a * .2, b: c.b * .16, g: c.ph });
      if (peint && c.mono) Metal.dess(c.mono, { w: 90, h: 210, r: 0, a: c.a * .3, b: c.b * .24, g: 2, m: [0, 0, 90, 210] });
      s.setProperty('--ang', ((T * 36) % 360).toFixed(1) + 'deg');
    });
    requestAnimationFrame(pas);
  };
  requestAnimationFrame(pas);
})();
