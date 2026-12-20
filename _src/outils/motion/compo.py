"""Films de site composés à partir des captures pleine page réelles : défilement, états (menu, tiroir), curseur ou doigt.
Chaque film est une liste d'étapes jouées à 30 i/s puis encodées en H.264."""
import cv2, numpy as np, subprocess, os, math
FPS = 30

def ease(k): return 4 * k ** 3 if k < .5 else 1 - (-2 * k + 2) ** 3 / 2

def charge(p, w):
    im = cv2.imread(p); h = round(im.shape[0] * w / im.shape[1])
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)

FLECHE = np.array([[0, 0], [0, 19], [4.5, 14.8], [8, 22], [11, 20.6], [7.6, 13.6], [13.5, 13.4]], np.float32)

class Film:
    def __init__(s, nom, W, H, doigt=False):
        s.nom, s.W, s.H, s.doigt = nom, W, H, doigt
        s.d = '/home/claude/mot/out/%s_c' % nom; os.makedirs(s.d, exist_ok=True)
        for f in os.listdir(s.d): os.remove(os.path.join(s.d, f))
        s.n = 0; s.cur = (W * .6, H * .6); s.vis = not doigt; s.rip = []
        s.fond = None  # fonction t -> image
    def _cur(s, im):
        x, y = s.cur
        for (rx, ry, t0) in list(s.rip):
            k = (s.n - t0) / 15
            if k > 1: s.rip.remove((rx, ry, t0)); continue
            r = int((16 if not s.doigt else 22) + 26 * k); a = 1 - k
            ov = im.copy(); cv2.circle(ov, (int(rx), int(ry)), r, (30, 30, 30), 2, cv2.LINE_AA); cv2.addWeighted(ov, a * .7, im, 1 - a * .7, 0, im)
        if s.doigt:
            if s.vis:
                ov = im.copy(); cv2.circle(ov, (int(x), int(y)), 22, (255, 255, 255), -1, cv2.LINE_AA); cv2.addWeighted(ov, .38, im, .62, 0, im)
                cv2.circle(im, (int(x), int(y)), 22, (60, 60, 60), 1, cv2.LINE_AA)
        elif s.vis:
            sc = s.W / 1280 * 1.25
            pts = (FLECHE * sc + np.array([x, y])).astype(np.int32)
            cv2.fillPoly(im, [pts], (17, 17, 17), cv2.LINE_AA); cv2.polylines(im, [pts], True, (255, 255, 255), max(1, int(1.4 * sc)), cv2.LINE_AA)
        return im
    def img(s, im):
        im = s._cur(im.copy()); cv2.imwrite('%s/%05d.jpg' % (s.d, s.n), im, [cv2.IMWRITE_JPEG_QUALITY, 92]); s.n += 1
    # --- étapes ---
    def tient(s, sec, rendu):
        for i in range(int(sec * FPS)): s.img(rendu())
    def vue(s, page, y):  # fenêtre de la page à la hauteur y
        y = int(max(0, min(y, page.shape[0] - s.H))); return page[y:y + s.H]
    def defile(s, page, y0, y1, sec, avant=None):
        n = int(sec * FPS)
        for i in range(n):
            y = y0 + (y1 - y0) * ease((i + 1) / n); s.img(s.vue(page, y))
    def va(s, x, y, sec, rendu):  # le curseur se déplace pendant que l'image est rendue
        x0, y0 = s.cur; n = int(sec * FPS)
        for i in range(n):
            k = ease((i + 1) / n); s.cur = (x0 + (x - x0) * k, y0 + (y - y0) * k - math.sin(k * math.pi) * 18 * (0 if s.doigt else 1)); s.img(rendu())
    def clic(s, rendu, att=.25):
        s.rip.append((s.cur[0], s.cur[1], s.n)); s.tient(att, rendu)
    def touche(s, x, y, rendu, att=.35):
        s.cur = (x, y); s.vis = True; s.tient(.18, rendu); s.clic(rendu, .2); s.vis = False; s.tient(att, rendu)
    def fondu(s, a, b, sec, mode='fondu'):
        n = int(sec * FPS)
        for i in range(n):
            k = ease((i + 1) / n)
            if mode == 'fondu': s.img(cv2.addWeighted(a, 1 - k, b, k, 0))
            elif mode == 'rideau':  # b se déroule depuis le haut (menu qui descend)
                im = a.copy(); h = int(b.shape[0] * k); im[:h] = b[:h]; s.img(im)
            elif mode == 'remonte':
                im = b.copy(); h = int(a.shape[0] * (1 - k)); im[:h] = a[:h]; s.img(im)
            elif mode == 'glisse':  # changement de page : la nouvelle monte
                off = int(s.H * (1 - k)); im = a.copy(); im = cv2.addWeighted(im, 1 - .35 * k, np.zeros_like(im), .35 * k, 0)
                im[off:] = b[:s.H - off]; s.img(im)
    def fin(s, larg):
        out = '/home/claude/mot/out/%s.mp4' % s.nom
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', s.d + '/%05d.jpg', '-vf', 'scale=%d:-2:flags=lanczos' % larg,
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', s.d + '/00003.jpg', '-vf', 'scale=%d:-2' % (960 if larg > 700 else 400), '-quality', '74', out.replace('.mp4', '.webp')], check=True)
        print(s.nom, s.n, 'images', '%d ko' % (os.path.getsize(out) // 1024))
