import sys,json;from filme import *
B='http://localhost:8791';O='/home/claude/w/ecr/fr/'
def faux(r):
    u=r.request.url
    if 'formulaire' in u: r.fulfill(status=303,headers={'Location':B+'/?rdv=envoye#rdv'},body='')
    elif 'gift-check' in u: r.fulfill(status=200,content_type='application/json',body=json.dumps({'found':True,'paid':True,'used':None,'expired':False,'amount':100,'pour':'Thomas','date':1797000000000}))
    else: r.fulfill(status=200,content_type='application/json',body='{"ok":true}')
RT=[('**/functions/v1/**',faux),('**/cdnjs.cloudflare.com/**',lambda r:r.abort())]
INI="addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body{margin:0}#sentText small,#giftOk small{display:none}';document.head.prepend(s)});"
def site(p):
    f=Film(p,1520,898,1,routes=RT,ini=INI);f.va(B+'/',2500);f.x,f.y=1010,560;f.debut(O+'pie_site');f.attend(1500);f.defile(f.haut('#t-metiers')-110,1900,350)
    m=f.g.locator('#metiers a, .metier, [class*=metier] article');print(m.count());f.bouge(470,560,700);f.attend(650);f.bouge(1060,540,800);f.attend(700)
    f.defile(f.haut('#realisations')-20,1900,500);f.clic(f.g.locator('#filters button').nth(2),apres=900);f.clic(f.g.locator('#filters button').nth(0),apres=700)
    f.defile(f.milieu('#booker'),2000,900);f.defile(f.milieu('.gift'),1900,1100);f.defile(0,2200,500);f.fin()
def pc(p,d,ini=''): return Film(p,1120,700,1600/1120,routes=RT,ini=INI+ini)
def rdv(p):
    f=pc(p,1);f.va(B+'/',1500);y=f.haut('#booker')-64;f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(2000);f.x,f.y=1000,780;f.debut(O+'pie_rdv');f.attend(700)
    f.clic('.choice[data-type=piercing]',apres=650);f.clic(f.g.locator('#pierceOpts button').nth(2),apres=450);f.clic('#nextBtn',apres=700)
    f.clic(f.g.locator('#days button:not([disabled])').nth(4),apres=550);f.clic(f.g.locator('#slots button:not(.grp)').nth(2),apres=450);f.clic('#nextBtn',apres=650)
    f.tape('#prenom','Léa');f.tape('#nom','Morvan');f.tape('#tel','06 12 34 56 78',38);f.tape('#mail','lea.morvan@mail.fr',34);f.attend(250);f.clic('#nextBtn',apres=1500);f.clic('#nextBtn',apres=300)
    f.g.wait_for_timeout(800);f.attend(2600);f.fin()
def cadeau(p):
    f=pc(p,1);f.va(B+'/',1500);y=f.milieu('.gift')+48;print('gift',f.g.evaluate("document.querySelector('.gift').getBoundingClientRect().height"));f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(2000);f.x,f.y=700,700;f.debut(O+'pie_cadeau');f.attend(700)
    f.clic(f.g.locator('#amounts button').nth(2),apres=500);f.tape('#gDe','Julie');f.tape('#gPour','Thomas');f.tape('#gMsg','Joyeux anniversaire !',44);f.tape('#gMail','julie@mail.fr',36);f.bouge(1250,300,600);f.attend(900);f.clic('#giftBtn',apres=300);f.g.wait_for_timeout(900);f.attend(900)
    f.defile(f.milieu('#giftOk')+20,900);f.attend(2200);f.fin()
def mob(p):
    # vues fixes sur téléphone, au double de la densité
    f=Film(p,390,844,3,mobile=True,routes=RT,ini=INI);f.va(B+'/',2500);s=lambda n:f.g.screenshot(path=f'/home/claude/w/pr/pie/m_{n}.png');f.g.evaluate("document.getElementById('__c').remove()")
    s('accueil');f.g.evaluate('y=>scrollTo(0,y)',f.haut('#t-metiers')-60);f.passe(1500);s('metiers');f.g.evaluate('y=>scrollTo(0,y)',f.haut('#realisations')-10);f.passe(1500);s('galerie')
    f.g.evaluate('y=>scrollTo(0,y)',f.haut('#booker')-60);f.passe(1500);s('rdv');f.g.locator('.choice[data-type=piercing]').click();f.passe(900);s('rdv2');f.g.evaluate('y=>scrollTo(0,y)',f.haut('.gift')-20);f.passe(1500);s('cadeau');f.g.evaluate('y=>scrollTo(0,y)',f.haut('.heal')-20);f.passe(1500);s('soins')
    f.g.evaluate('scrollTo(0,0)');f.passe(300);f.g.locator('.nav-burger').click();f.passe(1500);s('menu');f.b.close()
def mob2(p):
    f=Film(p,420,525,3,mobile=True,routes=RT,ini=INI);f.va(B+'/',2500);s=lambda n:f.g.screenshot(path=f'/home/claude/w/pr/pie/n_{n}.png');f.g.evaluate("document.getElementById('__c').remove()")
    s('accueil')
    for n,q,d in (('metiers','#t-metiers',30),('galerie','#realisations',-40),('rdv','#booker',30),('cadeau','.gift',10),('carte','.gift [class*=card],.gcard,#gcard',40),('soins','.heal',10),('soins2','#healOut',40)):
        try: f.g.evaluate('y=>scrollTo(0,y)',f.haut(q)-d);f.passe(1500);s(n)
        except Exception as e: print(n,str(e)[:80])
    f.g.evaluate('scrollTo(0,0)');f.passe(300);f.g.locator('.nav-burger').click();f.passe(1500);s('menu');f.b.close()
def bur(p):
    f=Film(p,1440,900,1.5,routes=RT,ini=INI);f.va(B+'/',2500);f.g.evaluate("document.getElementById('__c').remove()");s=lambda n:f.g.screenshot(path=f'/home/claude/w/pr/pie/b_{n}.png');s('accueil')
    for n,y in (('metiers',f.haut('#t-metiers')-90),('galerie',f.haut('#realisations')-10),('rdv',f.haut('#booker')-292),('cadeau',f.haut('.gift')-318),('soins',f.milieu('.heal')-20),('contact',f.haut('#contact'))): f.g.evaluate('y=>scrollTo(0,y)',y);f.passe(1800);s(n)
    f.b.close()
def carte(p):
    f=pc(p,1);f.va(B+'/',1500);f.g.locator('#amounts button').nth(2).click();f.g.fill('#gDe','Julie');f.g.fill('#gPour','Thomas');f.g.fill('#gMsg','Joyeux anniversaire !');f.g.fill('#gMail','julie@mail.fr');f.g.click('#giftBtn');f.g.wait_for_timeout(800);f.passe(1500)
    d=f.g.evaluate("document.querySelector('#giftCv').toDataURL('image/png')");open('/home/claude/w/pr/pie/cadeau_pdf.png','wb').write(base64.b64decode(d.split(',')[1]));f.b.close()
def soins(p):
    f=Film(p,420,525,3,mobile=True,routes=RT,ini=INI);f.va(B+'/',2500);g=f.g;g.evaluate("document.getElementById('__c').remove();document.querySelectorAll('button').forEach(b=>{if(getComputedStyle(b).position=='fixed')b.style.display='none'})")
    g.evaluate('y=>scrollTo(0,y)',f.haut('#healOut')-34);f.passe(1500);g.screenshot(path='/home/claude/w/pr/pie/n_soins3.png');f.b.close()
if __name__=='__main__':
    with sync_playwright() as p:
        for n in sys.argv[1:]: globals()[n](p)
