import json,sys
C=dict(ecran='pie.png',rot=-13,ouv=108,lum=1.15,table='#2A2230',mur='#5E4664',amb=.012,metal='#5A575F',
 lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,330000,(1.0,.80,.74)],['lisere',(85,48,60),(6,8,14),14,60,90000,(.70,.72,1.0)]],rt=.30,retro=.35,
 cadres={'plan':dict(px=(2600,1340),vise=(0,0,0),el=90,dist=420,mm=100,f=2,map=0),'plan-m':dict(px=(1100,1900),vise=(0,0,0),el=90,dist=420,mm=100,f=2,map=0),
         'tel-43':dict(px=(1600,1300),vise=(0,0,8.3),el=9,dist=95,mm=128,dec=(0,.0),f=.16,map=-2),
         'tel':dict(px=(2600,1400),vise=(0,0,8.3),el=9,dist=95,mm=80,dec=(-.19,.012),f=.16,map=-2),
         'tel-m':dict(px=(1700,1500),vise=(0,0,8.3),el=9,dist=95,mm=122,dec=(-.12,.0),f=.16,map=-2),
         'tel-carte':dict(px=(1000,1600),vise=(0,0,8.3),el=9,dist=95,mm=232,dec=(0,-.16),f=.16,map=-2),
         'tel-45':dict(px=(1260,1575),vise=(0,0,8.3),el=9,dist=95,mm=176,dec=(0,-.035),f=.16,map=-2),
         'tel-film':dict(px=(1600,1000),vise=(0,0,8.3),el=9,dist=95,mm=122,dec=(0,.004),f=.16,map=-2),
         'film':dict(px=(1600,1000),vise=(0,3,9.2),el=12,dist=170,mm=127,dec=(0,.004),f=.12,map=-4),
         'cover':dict(px=(2600,1400),vise=(0,4,8.5),el=13,dist=150,mm=66,dec=(-.220,.010),f=.14,map=-4),
         'cover-m':dict(px=(1700,1500),vise=(0,4,8.5),el=13,dist=150,mm=86,dec=(-.082,-.03),f=.14,map=-4),
         'cover-43':dict(px=(1600,1300),vise=(0,4,8.5),el=13,dist=150,mm=124,dec=(.0,.0),f=.14,map=-4),
         'carte':dict(px=(1000,1600),vise=(0,4,8.5),el=13,dist=150,mm=131,dec=(0,-.20),f=.14,map=-4)})
SOU=dict(ecran='sou.png',mur='#30357C',table='#1A1D42',metal='#55565F',lum=1.05,lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,330000,(1.0,.90,.80)],['lisere',(85,48,60),(6,8,14),14,60,90000,(.80,.84,1.0)]])
FIL=dict(ecran='fil.png',mur='#B3A2F2',table='#6A5BA8',metal='#5B5963',lum=.92,lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,235000,(1.0,.88,.84)],['lisere',(85,48,60),(6,8,14),14,60,90000,(.80,.80,1.0)]])
PLI=dict(ecran='pie.png',mur='#B8402F',table='#5E1E19',metal='#5B5963',cadre='#6E6B70',lum=.92,rot=-16,pos=(0,0),tel=dict(img='/home/claude/w/app/e/pli_home.png',ile=0),lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,170000,(1.0,.86,.78)],['lisere',(60,34,40),(2,4,10),14,50,70000,(1.0,.90,.84)]])
FLZ=dict(ecran='pie.png',mur='#4A25B5',table='#20134F',metal='#5B5963',cadre='#6A6672',lum=1.0,rot=-16,pos=(0,0),tel=dict(img="/home/claude/w/app/e/flz_budget.png",ile=0,socle_c='#F2B51E',socle_me=0),lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,330000,(1.0,.84,.80)],['lisere',(60,34,40),(2,4,10),14,50,110000,(.82,.78,1.0)]])
KER=dict(ecran='pie.png',mur='#17606B',table='#0A2E36',metal='#5B5963',cadre='#6A6B70',lum=.95,rot=-16,pos=(0,0),tel=dict(img='/home/claude/w/app/e/ker_accueil.png',ile=0,socle_c='#F2621F',socle_me=0),lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,230000,(1.0,.90,.82)],['lisere',(60,34,40),(2,4,10),14,50,80000,(1.0,.80,.66)]])
PLID={**PLI,'ecran':'/home/claude/w/app/e/pli_d_auj.png','rot':-8};PLID.pop('tel')
P={'ker':KER,'plid':PLID,'flz':FLZ,'pli':PLI,'pie':{},'sou':SOU,'fil':FIL}
import os
def go(vue,q,spp,out,**k): return json.dumps({**C,'vue':vue,'q':q,'spp':spp,'sortie':out,**k})
if __name__=='__main__': print(go(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],**{**P[sys.argv[5] if len(sys.argv)>5 else 'pie'],**(json.loads(sys.argv[6]) if len(sys.argv)>6 else {})}))
