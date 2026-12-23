from quad import *
O='/home/claude/w/pr/'
s=1.834;Z=lambda L,k:[(x*k,y*k) for x,y in L]
plat('y_e25_mp_2.png',[(622,66),(768,62),(790,691),(640,693)],440,1880,O+'e25/mp1.png');plat('y_e25_mp_2.png',[(778,106),(921,99),(950,704),(807,710)],440,1880,O+'e25/mp2.png')
R=[(378,226),(895,226),(895,589),(378,589)]
plat('y_e25_prog_5.png',R,1200,844,O+'e25/prog_hiver.png')
plat('mixe25.png',Z([(95,568),(538,645),(492,955),(46,875)],1.6),1200,844,O+'e25/prog_automne.png',rentre=4);plat('mixe25.png',Z([(563,299),(1003,376),(950,685),(511,610)],1.6),1200,844,O+'e25/prog_printemps.png',rentre=4)
plat('y_e25_kak_5.png',[(504,171-30),(767,171-30),(767,710-12),(504,710-12)],700,1440,O+'e25/kak.png',r=20)
plat('p26.png',[(434,60),(1008,88),(966,901),(393,872)],1000,1414,O+'e26/programme.png')
for y in('26','25'):
    plat(f'd{y}.png',[(206,100),(1079,160),(1050,597),(177,537)],1800,900,O+f'f{y}/dedans.png',affine=False);plat(f'd{y}.png',[(340,432),(1214,388),(1235,825),(361,869)],1800,900,O+f'f{y}/dehors.png',r=8)
im=cv2.imread('festin-d-mouettes-2026/depliant-m.webp');k=1.1686
g=plat(im,Z([(247,544),(541,473),(694,695),(390,774)],k),900,900,r=10);d=plat(im,Z([(541,473),(826,371),(984,579),(694,695)],k),900,900,r=10);cv2.imwrite(O+'f26/dedans_m.png',np.hstack([g,d]))
plat('ab26.png',Z([(219,240),(586,240),(591,799),(221,799)],1.4),1000,1414,O+'f26/affiche.png',r=8);plat('ab25.png',Z([(228,229),(567,229),(567,729),(228,729)],1.35),1000,1414,O+'f25/affiche.png',r=8)
# affiches 2026 : la planche des six
