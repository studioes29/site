"""Textures du « bel atelier » : écran du portable (outil de gestion), carte de visite, accréditations, visuels culture."""
from PIL import Image, ImageDraw, ImageFont
R = '/tmp/rd/'; SITE = '/home/claude/site/'
BEI, NOI, GRI = '#F7F4EC', '#141414', '#8B877F'
F = lambda s: ImageFont.truetype(R + 'br.ttf', s)
MONO = [(179.42, 76.92), (179.42, 158.43), (136.95, 158.43), (136.95, 174.56), (179.42, 174.56), (179.42, 223.32), (120.58, 223.32), (120.58, 207.07), (163.05, 207.07), (163.05, 190.93),
        (120.58, 190.93), (120.58, 142.05), (163.05, 142.05), (163.05, 125.92), (120.7, 125.92), (120.58, 109.55), (163.05, 109.55), (163.05, 93.3), (120.58, 93.3), (120.58, 76.92)]
def mono(d, cx, cy, h, col):
    k = h / (223.32 - 76.92)
    d.polygon([(cx + (x - 150) * k, cy + (y - 150.12) * k) for x, y in MONO], fill=col)

# ---- écran du portable : un outil de suivi, dans l'identité du site
W, H = 1752, 1140
im = Image.new('RGB', (W, H), BEI); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 300, H), fill=NOI); mono(d, 150, 110, 90, BEI)
for i, t in enumerate(['Demandes', 'Planning', 'Clients', 'Factures', 'Réglages']):
    y = 260 + i * 84
    if i == 0: d.rounded_rectangle((36, y - 34, 264, y + 34), 34, fill=BEI)
    d.text((70, y), t, font=F(30), fill=NOI if i == 0 else BEI, anchor='lm')
d.text((380, 120), 'Demandes', font=F(84), fill=NOI, anchor='lm')
d.text((1680, 120), 'Semaine 51', font=F(30), fill=GRI, anchor='rm')
for i, (n, t) in enumerate([('12', 'à traiter'), ('7', 'en cours'), ('31', 'livrées')]):
    x = 380 + i * 440
    d.rounded_rectangle((x, 210, x + 400, 420), 36, fill=NOI if i == 0 else BEI, outline=NOI, width=3)
    d.text((x + 40, 300), n, font=F(110), fill=BEI if i == 0 else NOI, anchor='lm'); d.text((x + 40, 380), t, font=F(30), fill=BEI if i == 0 else NOI, anchor='lm')
rows = [('Affiche de saison', 'Culture', 1.0), ('Mise à jour des horaires', 'Site', .7), ('Reportage du 21', 'Photo', .45), ('Export des adhérents', 'Outil', .25), ('Programme de janvier', 'Culture', .1)]
for i, (a, b, p) in enumerate(rows):
    y = 500 + i * 118
    d.line((380, y - 58, 1680, y - 58), fill=NOI, width=2)
    d.text((380, y), a, font=F(36), fill=NOI, anchor='lm'); d.text((1000, y), b, font=F(30), fill=GRI, anchor='lm')
    d.rounded_rectangle((1240, y - 12, 1680, y + 12), 12, outline=NOI, width=2); d.rounded_rectangle((1240, y - 12, 1240 + int(440 * p), y + 12), 12, fill=NOI)
im.save(R + 'lap_outil.png')

# ---- carte de visite
im = Image.new('RGB', (850, 550), BEI); d = ImageDraw.Draw(im); mono(d, 425, 240, 190, NOI)
d.text((425, 440), 'Studio ES', font=F(46), fill=NOI, anchor='mm'); im.save(R + 'carte.png')

# ---- accréditations de festival
for i, (fond, enc, t) in enumerate([(NOI, BEI, 'PHOTO'), (BEI, NOI, 'PRESSE')]):
    im = Image.new('RGB', (600, 840), fond); d = ImageDraw.Draw(im)
    d.rounded_rectangle((230, 40, 370, 76), 18, fill=enc)
    mono(d, 300, 300, 240, enc); d.text((300, 560), t, font=F(96), fill=enc, anchor='mm')
    d.text((300, 680), 'Accès scène', font=F(40), fill=enc, anchor='mm'); d.text((300, 760), '2027', font=F(40), fill=enc, anchor='mm')
    im.save(R + 'badge%d.png' % i)

# ---- visuels culture repris des études de cas du site
Image.open(SITE + 'projets/la-soute/img/affiche.webp').convert('RGB').save(R + 'cult_a.jpg', quality=92)
Image.open(SITE + 'projets/saisons-ellipse/img/s24a.webp').convert('RGB').crop((283, 323, 829, 1073)).save(R + 'cult_b.jpg', quality=92)
print('ok')
