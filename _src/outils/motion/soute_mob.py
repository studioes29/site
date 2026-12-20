import cv2, numpy as np, sys
sys.path.insert(0, '/home/claude/mot'); from compo import *
S = '/mnt/user-data/uploads/CLIENTS/LA SOUTE/Site internet/'
W, H = 600, 1298
ix = charge(S + 'full_m_index.jpg', W); mn = charge('/home/claude/mot/m_menu_propre.jpg', W)
ag = charge(S + 'full_m_agenda.jpg', W); co = charge(S + 'full_m_concert.jpg', W); dr = charge(S + 'm_drawer.jpg', W)
f = Film('so-mob', W, H, doigt=True)
v = lambda p, y: (lambda: f.vue(p, y))
f.tient(1.0, v(ix, 0)); f.defile(ix, 0, 1500, 1.5); f.tient(.6, v(ix, 1500)); f.defile(ix, 1500, 3700, 1.8); f.tient(1.0, v(ix, 3700))
f.defile(ix, 3700, 0, 1.3); f.tient(.3, v(ix, 0))
f.touche(546, 135, v(ix, 0), .1); f.fondu(f.vue(ix, 0), mn, .5, 'rideau'); f.tient(.8, lambda: mn)
f.touche(160, 250, lambda: mn, .1); f.fondu(mn, f.vue(ag, 0), .5, 'glisse'); f.tient(.9, v(ag, 0))
f.defile(ag, 0, 1900, 1.8); f.tient(.5, v(ag, 1900))
f.touche(251, 446, v(ag, 1900), .1); f.fondu(f.vue(ag, 1900), f.vue(co, 0), .5, 'glisse'); f.tient(1.1, v(co, 0))
f.defile(co, 0, 2606, 2.4); f.tient(.5, v(co, 2606))
f.touche(317, 900, v(co, 2606), .1)
a = f.vue(co, 2606); n = 22; voile = np.full_like(a, (120, 70, 70))
for i in range(n):
    k = ease((i + 1) / n); im = cv2.addWeighted(a, 1 - .45 * k, voile, .45 * k, 0)
    top = int(H * (1 - k)); im[top:] = dr[:H - top]; f.img(im)
f.tient(2.4, lambda: dr)
f.fin(600)
