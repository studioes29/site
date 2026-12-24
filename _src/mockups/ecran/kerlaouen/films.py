"""films de l'outil du club de Kerlaouen"""
import sys;sys.path.insert(0,'/home/claude/w/ecr');from filme import *
U='file:///home/claude/w/app/ker/app.html'
def film(p,d,suite):
    f=Film(p,390,844,2,mobile=True);f.va(U,1500);f.debut(d);suite(f,lambda l,ms=600:f.clic(l,apres=ms,marge=-9999));f.fin()
def pret(f,t):
    f.attend(1000);t('[data-k="8"]',900);t('[data-a=famille]:nth-child(2)',850);t('[data-k="48"]',800);t('[data-a=famille]:nth-child(3)',850);t('[data-k="88"]',900)
    t('[data-a=nom][data-v="Gaëlle Riou"]',1500);f.defile(0,900,1900)
def retour(f,t):
    f.attend(1000);t('[data-k="a:Titouan Guéguen"]',800);t('#feuille .tout',1100);t('[data-k="a:Nolwenn Abgrall"]',1000);t('#feuille .tout',1200);t('[data-k="a:Malo Tanguy"]',800);t('#feuille .tout',2300)
def revision(f,t):
    f.attend(700);t('[data-k="nav-rev"]',1200);t('[data-k="r97"]',1500);t('#feuille [data-a=revise]',1300)
    for n in(17,52,68): t(f'#v-rev .pastille[data-v="{n}"]',750 if n<68 else 1900)
if __name__=='__main__':
    with sync_playwright() as p:
        for n in sys.argv[1:]: film(p,'/home/claude/w/ecr/fr/ker_'+n,globals()[n])
