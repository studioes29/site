"""films des deux applications, image par image"""
import sys;sys.path.insert(0,'/home/claude/w/ecr');from filme import *
A='file:///home/claude/w/app/'
def roule(f,y,ms=1200,apres=0):
    q="document.querySelector('.ecran:not(.cache):not(.dessous)')";y0=f.g.evaluate(q+'.scrollTop');m=f.g.evaluate(f'{q}.scrollHeight-{q}.clientHeight');y=min(y,m);n=round(ms*.03)
    for i in range(1,n+1): f.g.evaluate('y=>%s.scrollTop=y'%q,y0+(y-y0)*ease(i/n));f.image()
    f.attend(apres)
def flz(p,ecran,d,suite):
    f=Film(p,390,844,2,mobile=True);f.va(A+'flouz/index.html#'+ecran,2600);f.debut(d);suite(f,lambda l,ms=600,**k:f.clic(l,apres=ms,marge=-99,**k));f.fin()
def tableau(f,t):
    f.attend(700);roule(f,150,900,300)
    for k,ms in(('Loyer',1500),('Électricité',1900),('Logement',1500)): t(f'#chips .chip[data-k="{k}"]',ms)
    roule(f,0,900,700)
def budget(f,t):
    f.attend(700);roule(f,330,1300,500);roule(f,0,1000,200);t('#vers-inv',1100)
    t('#rev',100);f.g.evaluate("()=>{efface('rev')}");f.attend(750);f.g.evaluate("()=>{tape('rev','2400')}");f.attend(1700)
    t('#ep',100);f.g.evaluate("()=>{efface('ep')}");f.attend(500);f.g.evaluate("()=>{tape('ep','15')}");f.attend(1300);roule(f,220,1100,1200);t('.tab button[data-e=budget]',1300)
def saisie(f,t):
    f.attend(700);t('#plus',800)
    for k in('1','2',',','5','0'): t(f'#clav b[data-t="{k}"]',60)
    f.attend(250);t('#choixcat',650);t('#cats2 div[data-n=Sorties]',800);t('#ajout',2300)
def pli(p,d,T,v=1.3,pause=24):
    """T : liste de (scène, début, fin) ; le prototype a son propre temps"""
    f=Film(p,390,844,2,mobile=False);f.g.goto(A+'pli/app.html');f.g.wait_for_timeout(700);f.debut(d);D=f.g.evaluate('DEB')
    for s,a,b in T:
        for i in range(round((b-a)*30*v)): f.g.evaluate(f'FR({D[s]+a+i/30/v+1e-4})');f.image()
        for i in range(pause): f.image()
    f.fin()
def bureau(p,d):
    import runpy;D=runpy.run_path('/home/claude/w/app/pli/desk.py');f=Film(p,1184,740,1.7);f.g.goto(A+'pli/app.html');f.g.add_style_tag(content=D['CSS']);f.g.evaluate(D['JS'],'auj');f.g.wait_for_timeout(500);f.g.evaluate(CURSEUR);f.x,f.y=640,560;f.debut(d)
    N=lambda i:f.g.locator('.N .i').nth(i);f.attend(900);b=f.g.locator('.A .bt').nth(1);f.clic(b,apres=60,marge=-99);f.g.evaluate("()=>{const b=document.querySelectorAll('.A .bt')[1];b.style.background='#1C2354';b.textContent='Envoyée'}");f.attend(900)
    for i,v,ms in((1,'cli',2100),(3,'arg',1900),(4,'vei',1900),(0,'auj',1100)):
        f.clic(N(i),apres=0,marge=-99);f.g.evaluate(D['JS'],v);f.attend(ms)
    f.fin()
if __name__=='__main__':
    with sync_playwright() as p:
        for n in sys.argv[1:]:
            o='/home/claude/w/ecr/fr/'+n
            if n=='flz_tableau': flz(p,'tableau',o,tableau)
            if n=='flz_budget': flz(p,'budget',o,budget)
            if n=='flz_saisie': flz(p,'trans',o,saisie)
            if n=='pli_relance': pli(p,o,[('lock',.6,2.75),('home',.2,2.6),('msg',0,5.6)],1.15,14)
            if n=='pli_devis': pli(p,o,[('cli',0,3.6),('dev',0,4.0)])
            if n=='pli_bureau': bureau(p,o)
