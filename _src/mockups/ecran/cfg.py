import json,sys
C=dict(ecran='pie.png',rot=-13,ouv=108,lum=1.15,table='#2A2230',mur='#5E4664',amb=.012,metal='#5A575F',
 lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,330000,(1.0,.80,.74)],['lisere',(85,48,60),(6,8,14),14,60,90000,(.70,.72,1.0)]],rt=.30,retro=.35,
 cadres={'cover':dict(px=(2600,1400),vise=(0,4,8.5),el=13,dist=150,mm=66,dec=(-.220,.010),f=.14,map=-4),
         'cover-m':dict(px=(1700,1500),vise=(0,4,8.5),el=13,dist=150,mm=86,dec=(-.082,-.03),f=.14,map=-4),
         'cover-43':dict(px=(1600,1300),vise=(0,4,8.5),el=13,dist=150,mm=124,dec=(.0,.0),f=.14,map=-4),
         'carte':dict(px=(1000,1600),vise=(0,4,8.5),el=13,dist=150,mm=131,dec=(0,-.20),f=.14,map=-4)})
SOU=dict(ecran='sou.png',mur='#30357C',table='#1A1D42',metal='#55565F',lum=1.05,lampes=[['fenetre',(-95,-30,90),(10,40,10),26,60,330000,(1.0,.90,.80)],['lisere',(85,48,60),(6,8,14),14,60,90000,(.80,.84,1.0)]])
P={'pie':{},'sou':SOU}
def go(vue,q,spp,out,**k): return json.dumps({**C,'vue':vue,'q':q,'spp':spp,'sortie':out,**k})
if __name__=='__main__': print(go(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],**P[sys.argv[5] if len(sys.argv)>5 else 'pie']))
