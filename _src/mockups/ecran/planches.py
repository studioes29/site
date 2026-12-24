import subprocess,json,sys
import cfg
W='/home/claude/w/pr/'
def jeu(n):
    a=lambda k:W+f'{n}/b_{k}.png';t=lambda k:W+f'{n}/t_{k}.png'
    e=lambda k:f'/home/claude/w/app/e/{n}_{k}.png'
    if n=='flz':
        w=11.2;H=w*2.135;P=[('tel',e(k),i*(w+2.5),(0,5.6)[i%2],w,H) for i,k in enumerate(('tableau','budget','inverse','objectifs','semaine','saisie'))]
        M=[('tel',e(k),(i%2)*17.6,(i//2)*36.4,15.9,15.9*2.135) for i,k in enumerate(('tableau','budget','objectifs','semaine','inverse','saisie'))];return P,M
    if n=='ker':
        w=11.2;H=w*2.135;P=[('tel',e(k),i*(w+2.5),(0,5.6)[i%2],w,H) for i,k in enumerate(('accueil','choix','revision','rentre'))]+[('papier',e('etiq'),4*(w+2.5)+.4,-.1,21,29.7)]
        M=[('tel',e(k),(i%2)*17.7,(i//2)*36.4,15.9,15.9*2.135) for i,k in enumerate(('accueil','choix','revision','rentre'))]+[('papier',e('etiq_m'),0,73.2,33.6,21)];return P,M
    if n=='pli':
        w=10.82;H=w*2.135;y=H+2.6;P=[('ecran',e('d_auj'),0,0,50,31.4),('ecran',e('d_arg'),0,34,24,15.24),('ecran',e('d_vei'),26,34,24,15.24)]+[('tel',e(k),53+i*(w+2.4),0,w,H) for i,k in enumerate(('home','cli','dev'))]+[('ecran',e('d_cli'),53,y,3*w+4.8,49.24-y)]
        M=[('ecran',e('d_auj'),0,0,33.6,21.2)]+[('tel',e(k),i*11.8,23.6,10,21.4) for i,k in enumerate(('home','cli','dev'))]+[('ecran',e('d_cli'),0,47.4,33.6,21.2),('ecran',e('d_arg'),0,71,33.6,21.2)];return P,M
    if n=='pie':
        t=lambda k:W+f'pie/m_{k}.png'
        P=[('ecran',a('accueil'),0,0,50,31.4),('ecran',a('rdv'),0,34,24,15.24),('ecran',a('cadeau'),26,34,24,15.24)]
        w=11.74;H=w*2.135;P+=[('tel',t(k),53+i*(w+2.4),0,w,H) for i,k in enumerate(('metiers','galerie','rdv2'))];y=H+2.6;B=49.24-y;ch=(B-1)/2;cw=ch*1.545;x2=53+cw+2.4;w2=3*w+4.8-cw-2.4;h1=w2*.3255
        P+=[('papier',W+'pie/cv1.jpg',53,y,cw,ch),('papier',W+'pie/cv2.jpg',53,y+ch+1,cw,ch),('papier',W+'pie/cc_r.jpg',x2,y,w2,h1),('papier',W+'pie/cadeau_pdf.png',x2,49.24-w2*.625,w2,w2*.625)]
        M=[('ecran',a('accueil'),0,0,33.6,21.2),('tel',t('metiers'),0,23.6,10,21.4),('tel',t('galerie'),11.8,23.6,10,21.4),('tel',t('rdv2'),23.6,23.6,10,21.4),('papier',W+'pie/cc_r.jpg',0,47.6,20.4,6.95),('papier',W+'pie/cv1.jpg',22.6,47.6,11,6.95),('ecran',a('cadeau'),0,57.2,33.6,21.2)]
        return P,M
    P=[('ecran',a('accueil'),0,0,50,31.4),('ecran',a('exemples'),0,34,24,15.24),('ecran',a('formules'),26,34,24,15.24)]
    w=10.82;H=w*2.135;y=H+2.6;P+=[('tel',t('accueil'),53,0,w,H),('tel',t('espace'),53+w+2.4,0,w,H),('tel',t('decline'),53+2*(w+2.4),0,w,H),('ecran',a('espace'),53,y,3*w+4.8,49.24-y)]
    M=[('ecran',a('accueil'),0,0,33.6,21.2),('tel',t('accueil'),0,23.6,10,21.4),('tel',t('espace'),11.8,23.6,10,21.4),('tel',t('decline'),23.6,23.6,10,21.4),('ecran',a('exemples'),0,47.4,33.6,21.2),('ecran',a('formules'),0,71,33.6,21.2)]
    return P,M
def go(n,q,spp,m=0):
    P=jeu(n)[m];w=max(p[2]+p[4] for p in P);h=max(p[3]+p[5] for p in P);P=[(t,i,x-w/2,y-h/2,a,b) for t,i,x,y,a,b in P];v='plan-m' if m else 'plan'
    c=json.loads(cfg.go(v,q,spp,f's_{n}/{"planche-m" if m else "planche"}',**cfg.P[n]));F=c['cadres'][v]
    if m: L=w+6;F['px']=(1100,round(1100*(h+7)/L))
    else: L=max(w*1.085,(h+8.5)*1.94)
    F['mm']=36*F['dist']/L;c['planche']=P;c.pop('tel',None);c['mur_y']=200;
    if n=='pie': c['table']='#4A3650'
    c['lampes']=[['fenetre',(-150,130,190),(0,0,0),50,110,c['lampes'][0][5]*(9 if n=='pie' else 6),c['lampes'][0][6]]];c['cadres'][v]=F
    r=subprocess.run(['python3','scene.py',json.dumps(c)],capture_output=True,text=True);print(r.stderr[-300:] if r.returncode else '');subprocess.run(['python3','tirage.py',f's_{n}/{"planche-m" if m else "planche"}.npy',f's_{n}/{"planche-m" if m else "planche"}.png'])
if __name__=='__main__':
    q,spp=int(sys.argv[1]),int(sys.argv[2])
    for a in sys.argv[3:]: n,m=(a.split(':')+['0'])[:2];go(n,q,spp,int(m))
