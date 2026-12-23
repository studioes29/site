import cv2,sys
D='/home/claude/site/projets/mjc-la-marelle/img/'
def s(src,n,w,q=86,petit=0):
    a=cv2.imread(f's/{src}.png');f=lambda W:a if W>=a.shape[1] else cv2.resize(a,(W,round(a.shape[0]*W/a.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(D+n+'.webp',f(w),[cv2.IMWRITE_WEBP_QUALITY,q])
    if petit: cv2.imwrite(D+f'{n}-{petit}.webp',f(petit),[cv2.IMWRITE_WEBP_QUALITY,q-4])
s('cover','cover',2600,84);s('cover-m','cover-m',1700,84);s('cover-43','cover-43',1600,84);s('carte','carte',960,84,480)
s('planche','planche',2600,86,900);s('planche-m','planche-m',1100,84)
a=cv2.imread('s/cover.png')[210:210+945,800:2600];cv2.imwrite(D+'og.jpg',cv2.resize(a,(1200,630),interpolation=cv2.INTER_AREA),[1,88])
