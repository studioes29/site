"""pose les films des deux applications dans leur pièce et les encode"""
import sys,subprocess;from filme import encode
S='/home/claude/site/projets/'
L={'kpret':('p_ker','ker_pret','kerlaouen/mo/pret',.95,.36),'kretour':('p_ker','ker_retour','kerlaouen/mo/retour',.95,.97),'krevision':('p_ker','ker_revision','kerlaouen/mo/revision',.95,.3),
   'tableau':('p_flz','flz_tableau','flouz/mo/tableau',1.0,.3),'budget':('p_flz2','flz_budget','flouz/mo/budget',1.0,.06),'saisie':('p_flz','flz_saisie','flouz/mo/saisie',1.0,.66),
   'relance':('p_pli','pli_relance','plateforme-interne/mo/relance',.92,.38),'devis':('p_pli','pli_devis','plateforme-interne/mo/devis',.92,.35),'bureau':('p_plid','pli_bureau','plateforme-interne/mo/bureau',.92,.36)}
for n in sys.argv[1:]:
    r,f,o,l,a=L[n];print(subprocess.run(['python3','ecran_film.py',r,'fr/'+f,'-',str(l),'fx/'+f],capture_output=True,text=True).stdout.strip());encode('fx/'+f,S+o,affiche=a)
