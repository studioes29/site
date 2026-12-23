"""Films de sites, image par image : le temps de la page est tenu par le script (minuteries, requestAnimationFrame, animations et transitions CSS).
Trente images par seconde exactes, quelle que soit la machine."""
import base64,os,math,random,subprocess
from playwright.sync_api import sync_playwright
HORLOGE=r"""
(()=>{let T=0,id=1;const D0=Date.now(),RD=Date,M=new Map(),F=new Map();
performance.now=()=>T;Date.now=()=>D0+T;window.Date=class extends RD{constructor(...a){a.length?super(...a):super(D0+T)}static now(){return D0+T}};
const st=(f,d=0,...a)=>{const i=id++;M.set(i,{f,a,t:T+Math.max(0,+d||0)});return i};
window.setTimeout=(f,d,...a)=>st(typeof f=='function'?f:()=>eval(f),d,...a);window.setInterval=(f,d=0,...a)=>{const i=id++;M.set(i,{f,a,t:T+Math.max(4,d),d:Math.max(4,d)});return i};
window.clearTimeout=window.clearInterval=i=>{M.delete(i)};
window.requestAnimationFrame=f=>{const i=id++;F.set(i,f);return i};window.cancelAnimationFrame=i=>F.delete(i);
const A=new WeakMap();
const anim=()=>{for(const a of document.getAnimations()){if(a.timeline!==document.timeline)continue;let s=A.get(a);if(!s){if(a.playState==='finished')continue;s={t:T,c:+a.currentTime||0};A.set(a,s);try{a.pause()}catch(e){continue}}
 const e=a.effect&&a.effect.getComputedTiming().endTime,c=s.c+(T-s.t);try{if(e!==Infinity&&c>=e){A.delete(a);a.finish()}else a.currentTime=c}catch(x){}}};
window.__tick=dt=>{const f=T+dt;for(let g=0;g<4000;g++){let b=null,k=0;for(const [i,m] of M)if(m.t<=f&&(!b||m.t<b.t)){b=m;k=i}if(!b)break;T=Math.max(T,b.t);if(b.d)b.t+=b.d;else M.delete(k);try{b.f(...b.a)}catch(e){console.error(e)}}
 T=f;const q=[...F.values()];F.clear();for(const x of q)try{x(T)}catch(e){console.error(e)}anim();for(const v of document.querySelectorAll('video')){if(!v.paused&&v.duration)v.currentTime=(T/1000)%v.duration}};
window.__T=()=>T;})();
"""
FLECHE='<svg width="24" height="30" viewBox="0 0 24 30" style="filter:drop-shadow(0 1px 1.6px rgba(0,0,0,.45))"><path d="M3 2.2v20.3l5-4.7 3.1 7.4 3.7-1.5-3.1-7.2h6.8z" fill="#111" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>'
CURSEUR="""()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;left:0;top:0;z-index:2147483647;pointer-events:none;will-change:transform;transform:translate(-99px,-99px)';c.innerHTML=`%s`;document.documentElement.append(c);const s=document.createElement('style');s.textContent='*{cursor:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}';document.documentElement.append(s)}"""%FLECHE
DOIGT=CURSEUR.replace(FLECHE,'').replace("transform:translate(-99px,-99px)'","width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(120,120,130,.34);box-shadow:inset 0 0 0 1px rgba(255,255,255,.5),0 1px 6px rgba(0,0,0,.25);opacity:0;transform:translate(-99px,-99px)'")
ease=lambda k:k*k*k*(k*(6*k-15)+10)
class Film:
    def __init__(s,p,w=1280,h=800,ech=1.25,mobile=False,routes=None,ini=''):
        s.b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--lang=fr-FR','--font-render-hinting=none'])
        s.c=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=ech,is_mobile=mobile,has_touch=mobile,locale='fr-FR',timezone_id='Europe/Paris',bypass_csp=True)
        s.c.add_init_script(HORLOGE+ini);s.mob=mobile;s.g=s.c.new_page();s.x,s.y=w*.62,h*.55;s.w,s.h=w,h;s.n=0;s.d=None;s.rd=random.Random(3)
        for u,f in (routes or []): s.c.route(u,f)
        s.cdp=s.c.new_cdp_session(s.g)
    def va(s,u,ms=3000):
        s.g.goto(u,wait_until='load');s.g.wait_for_timeout(700);s.g.evaluate(DOIGT if s.mob else CURSEUR);s.passe(ms);s.g.wait_for_timeout(300)
    def passe(s,ms,pas=33.3333):
        for _ in range(max(1,round(ms/pas))): s.g.evaluate('d=>__tick(d)',pas);
    def debut(s,d):
        os.makedirs(d,exist_ok=True)
        for k in os.listdir(d): os.remove(d+'/'+k)
        s.d=d;s.n=0;s._cur()
    def _cur(s):
        if not s.mob: s.g.evaluate("([x,y])=>{const c=document.getElementById('__c');if(c)c.style.transform=`translate(${x-3}px,${y-2}px)`}",[s.x,s.y])
    def image(s):
        s.g.evaluate('d=>__tick(d)',1000/30)
        if s.d: r=s.cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':95});open(f'{s.d}/{s.n:04d}.jpg','wb').write(base64.b64decode(r['data']));s.n+=1
    def attend(s,ms):
        for _ in range(round(ms*30/1000)): s.image()
    def bouge(s,x,y,ms=None):
        x0,y0=s.x,s.y;L=math.hypot(x-x0,y-y0);ms=ms or 320+L*.85;n=max(4,round(ms*.03));b=(s.rd.random()-.5)*.22*L;ux,uy=(-(y-y0)/(L+1e-6),(x-x0)/(L+1e-6))
        for i in range(1,n+1):
            k=ease(i/n)**.92;a=math.sin(math.pi*k)*b*.5;s.x,s.y=x0+(x-x0)*k+ux*a,y0+(y-y0)*k+uy*a;s.g.mouse.move(s.x,s.y);s._cur();s.image()
    def boite(s,l):
        l=s.g.locator(l).first if isinstance(l,str) else l;return l.bounding_box()
    def vers(s,l,dx=.5,dy=.55,marge=95):
        r=s.boite(l)
        if r['y']<marge or r['y']+r['height']>s.h-marge: s.defile(s.g.evaluate('scrollY')+r['y']+r['height']/2-s.h*.52,900);r=s.boite(l)
        s.bouge(r['x']+r['width']*dx,r['y']+r['height']*dy);return r
    def clic(s,l,dx=.5,dy=.55,apres=500,marge=95):
        if s.mob:
            r=s.boite(l)
            if r['y']<marge or r['y']+r['height']>s.h-marge: s.defile(s.g.evaluate('scrollY')+r['y']+r['height']/2-s.h*.5,900);r=s.boite(l)
            x,y=r['x']+r['width']*dx,r['y']+r['height']*dy
            for k in (.3,.7,1,1): s._doigt(x,y,k);s.image()
            s.g.touchscreen.tap(x,y)
            for k in (.9,.6,.3,0): s._doigt(x,y,k);s.image()
        else:
            s.vers(l,dx,dy,marge);s.attend(130);s.g.mouse.down();s.image();s.image();s.g.mouse.up()
        s.attend(apres)
    def _doigt(s,x,y,k): s.g.evaluate("([x,y,k])=>{const c=document.getElementById('__c');if(!c)return;c.style.opacity=k;c.style.transform=`translate(${x}px,${y}px) scale(${1.25-.25*k})`}",[x,y,k])
    def defile(s,y,ms=1400,apres=0):
        y0=s.g.evaluate('scrollY');m=s.g.evaluate('document.documentElement.scrollHeight-innerHeight');y=max(0,min(m,y));n=round(ms*.03)
        for i in range(1,n+1): s.g.evaluate('y=>scrollTo(0,y)',y0+(y-y0)*ease(i/n));s.image()
        s.attend(apres)
    def tape(s,l,t,ms=62):
        s.clic(l,.25,apres=120)
        for ch in t: s.g.keyboard.type(ch);s.attend(ms*(.6+.8*s.rd.random()))
    def haut(s,sel): return s.g.evaluate('q=>{const e=document.querySelector(q);return e.getBoundingClientRect().top+scrollY}',sel)
    def milieu(s,sel): return s.g.evaluate('q=>{const r=document.querySelector(q).getBoundingClientRect();return r.top+scrollY-(innerHeight-r.height)/2}',sel)
    def fin(s): print(s.d,s.n,round(s.n/30,1),'s');s.b.close()
def encode(d,sortie,larg=1600,crf=21,affiche=.35,fondu=10):
    """boucle : les dernières images se fondent dans les premières"""
    import cv2
    F=sorted(f for f in os.listdir(d) if f.endswith('.jpg'));N=len(F);R=lambda i:cv2.imread(f'{d}/{F[i]}');h,w=R(0).shape[:2]
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf',str(crf),'-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf',f'scale={larg}:-2:flags=lanczos:out_color_matrix=bt709','-movflags','+faststart','-an',sortie+'.mp4'],stdin=subprocess.PIPE)
    for i in range(fondu,N):
        z=R(i)
        if i>=N-fondu:t=(i-(N-fondu)+1)/(fondu+1);z=cv2.addWeighted(z,1-t,R(i-(N-fondu)),t,0)
        p.stdin.write(z.tobytes())
    p.stdin.close();p.wait();a=R(int(N*affiche));a=cv2.resize(a,(larg,round(h*larg/w)),interpolation=3) if w!=larg else a;cv2.imwrite(sortie+'.webp',a,[64,86]);print(sortie,N,round(os.path.getsize(sortie+'.mp4')/1e6,1),'Mo')
