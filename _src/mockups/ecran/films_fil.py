import sys,json;from filme import *
B='http://localhost:8792';O='/home/claude/w/ecr/fr/'
RT=[('**/*',lambda r:r.fallback() if 'localhost' in r.request.url or r.request.url.startswith('data') else r.abort())]
def site(p):
    f=Film(p,1520,898,1,routes=RT);f.va(B+'/',3500);H=f.g.evaluate('document.documentElement.scrollHeight');print('h',H);f.x,f.y=900,520;f.debut(O+'fil_site');f.attend(1300)
    f.bouge(1290,360,700);f.attend(400)
    f.defile(800,1800,500);f.defile(4300,7600,900);f.defile(H-3600,3200,900);f.fin()
def mois(p):
    f=Film(p,1280,800,1.25,routes=RT);f.va(B+'/formules/',2500);t=f.g.locator('h2',has_text='Composez').first.bounding_box();y=t['y']+f.g.evaluate('scrollY')-60;f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(2500)
    bt=lambda t:f.g.locator('button:visible',has_text=t).first
    y=f.g.evaluate("()=>{const e=[...document.querySelectorAll('p')].find(e=>e.textContent.includes('Touchez'));return e.getBoundingClientRect().bottom+scrollY+34}");f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(1200)
    f.x,f.y=700,300;f.debut(O+'fil_mois');f.attend(800);k=dict(marge=-50)
    for t,w in (('Lettre',900),('Story',800),('Actualité',900),('Kakémono',900)): f.clic(bt(t),.12,apres=w,**k)
    f.bouge(420,700,700);f.attend(1900);f.fin()
def bur(p):
    D='/home/claude/w/pr/fil/'
    for n,u,y in (('accueil','/',0),('exemples','/exemples/',0),('formules','/formules/',0),('espace','/espace/?demo',0),('fonct','/fonctionnement/',0),('affiche','/',2600)):
        f=Film(p,1440,900,1.5,routes=RT);f.va(B+u,3500);f.g.evaluate("document.getElementById('__c').remove()");f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(1800);f.g.screenshot(path=D+f'b_{n}.png');f.b.close()
def tel(p):
    D='/home/claude/w/pr/fil/'
    for n,u,y in (('accueil','/',0),('decline','/',3800),('espace','/espace/?demo',0),('exemples','/exemples/',330),('compose','/',2000)):
        f=Film(p,390,844,2.5,mobile=True,routes=RT);f.va(B+u,3500);f.g.evaluate("document.getElementById('__c').remove()");f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(1800);f.g.screenshot(path=D+f't_{n}.png');f.b.close()
def espace(p):
    f=Film(p,1200,750,1600/1200,routes=RT);f.va(B+'/espace/?demo',4000);f.x,f.y=640,560
    v=lambda t:f.g.locator('button:visible',has_text=t).first
    f.debut(O+'fil_espace');f.attend(1100);f.clic(v('Je valide'),apres=1500,marge=20);f.clic(v('Pièce suivante'),apres=1100,marge=20);f.clic(v('Je valide'),apres=1700,marge=20)
    f.defile(760,1700,700);f.clic(v('Donner mon accord'),apres=1200);f.defile(1560,1700,900);f.defile(2350,1700,1500);f.fin()
def mob(p):
    f=Film(p,420,525,3,mobile=True,routes=RT);D='/home/claude/w/pr/fil/';os.makedirs(D,exist_ok=True);s=lambda n:f.g.screenshot(path=D+f'n_{n}.png')
    for n,u,L in (('a','/',(0,500,1200,2000,2900,3800)),('e','/espace/?demo',(0,420,900,1500)),('x','/exemples/',(0,330,800)),('f','/formules/',(0,300,700))):
        f.va(B+u,3500);f.g.evaluate("document.getElementById('__c').remove()")
        for i,y in enumerate(L): f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(1500);s(n+str(i))
    f.b.close()
if __name__=='__main__':
    with sync_playwright() as p:
        for n in sys.argv[1:]: globals()[n](p)
