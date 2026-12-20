import cv2, numpy as np, sys
sys.path.insert(0, '/home/claude/mot'); from compo import *
S = '/mnt/user-data/uploads/CLIENTS/LA SOUTE/Site internet/'
W, H = 1280, 800
home = cv2.resize(cv2.imread('/home/claude/site/projets/la-soute/img/d-accueil.webp'), (W, H), interpolation=cv2.INTER_AREA)
mega = charge(S + 'd_mega.jpg', W)
ag = charge(S + 'full_d_agenda.jpg', W); co = charge(S + 'full_d_concert.jpg', W); dr = charge(S + 'd_drawer.jpg', W)
# tiroir sans le message (zone du message reconstituée), puis le message seul
x0, y0, x1, y1 = 30, 690, 296, 770
masque = np.zeros(dr.shape[:2], np.uint8); masque[y0:y1, x0:x1] = 255
fond_dr = cv2.inpaint(dr, masque, 9, cv2.INPAINT_TELEA); fond_dr[:, :x0] = dr[:, :x0]
toast = dr[y0:y1, x0:x1].copy()
# curseurs incrustés dans les captures : retirés, le film a le sien
def gomme(im, x0, y0, x1, y1, blanc=False):
    m = np.zeros(im.shape[:2], np.uint8)
    if blanc: z = im[y0:y1, x0:x1]; m[y0:y1, x0:x1] = ((z[:, :, 0] > 140) * 255).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    else: m[y0:y1, x0:x1] = 255
    return cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
home = gomme(home, 188, 782, 214, 800, True)
mega = gomme(mega, 420, 49, 445, 78)
for im in (dr, fond_dr): im[204:264, 1208:1262] = dr[267:327, 1208:1262].copy() if im is fond_dr else im[204:264, 1208:1262]
pl = dr[268:328, 1208:1262].copy(); dr[205:265, 1208:1262] = pl; fond_dr[205:265, 1208:1262] = pl
f = Film('so-site', W, H)
f.cur = (760, 520)
f.tient(1.0, lambda: home)
f.va(424, 44, .9, lambda: home)
f.fondu(home, mega, .45, 'rideau'); f.tient(.5, lambda: mega)
f.va(644, 168, .8, lambda: mega); f.clic(lambda: mega, .2)
f.fondu(mega, f.vue(ag, 0), .55, 'glisse'); f.tient(.9, lambda: f.vue(ag, 0))
f.va(700, 560, .6, lambda: f.vue(ag, 0))
f.defile(ag, 0, 520, 1.4); f.tient(.3, lambda: f.vue(ag, 520))
f.va(620, 285, .7, lambda: f.vue(ag, 520)); f.clic(lambda: f.vue(ag, 520), .2)
f.fondu(f.vue(ag, 520), f.vue(co, 0), .55, 'glisse'); f.tient(1.2, lambda: f.vue(co, 0))
f.defile(co, 0, 900, 1.6); f.tient(.5, lambda: f.vue(co, 900))
f.va(450, 398, .7, lambda: f.vue(co, 900)); f.clic(lambda: f.vue(co, 900), .5)
f.va(1003, 480, .8, lambda: f.vue(co, 900)); f.clic(lambda: f.vue(co, 900), .15)
# le tiroir arrive : la page s'assombrit, le panneau glisse depuis la droite
a = f.vue(co, 900); n = 20; bx = 862
for i in range(n):
    k = ease((i + 1) / n); im = cv2.addWeighted(a, 1 - k, fond_dr, k, 0)
    pan = fond_dr[:, bx:]; off = int((W - bx) * (1 - k)); im[:, bx:] = cv2.addWeighted(a[:, bx:], 1 - k, fond_dr[:, bx:], k, 0)
    if off < W - bx: im[:, bx + off:] = pan[:, :W - bx - off]
    f.img(im)
f.tient(.6, lambda: fond_dr)
f.va(1234, 236, .7, lambda: fond_dr); f.clic(lambda: fond_dr, .5)
f.va(1190, 572, .7, lambda: fond_dr); f.clic(lambda: fond_dr, .3)
n = 18
for i in range(n):
    k = ease((i + 1) / n); im = fond_dr.copy(); dy = int((1 - k) * 120)
    yy = y0 + dy; h = min(y1 - y0, H - yy)
    if h > 0: im[yy:yy + h, x0:x1] = cv2.addWeighted(toast[:h], k, im[yy:yy + h, x0:x1], 1 - k, 0)
    f.img(im)
f.tient(2.2, lambda: dr)
f.fin(1280)
