
# ================================================================ v3 : le bel atelier (anthracite, noyer, acier noir, beige)
def walnut_mat(name, light='#C79A6B', dark='#8A5A35', sc=9):
    m = mat(name, rough=.38, coat=.25, coatr=.2)
    N, L, b = nodes(m)
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, sc, 1)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Y'; wv.inputs['Scale'].default_value = 2.4; wv.inputs['Distortion'].default_value = 8; wv.inputs['Detail'].default_value = 4
    L.new(mp.outputs['Vector'], wv.inputs['Vector'])
    fine = N.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 300; fine.inputs['Detail'].default_value = 3
    mp2 = N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (1, 50, 1); L.new(tc.outputs['Object'], mp2.inputs['Vector']); L.new(mp2.outputs['Vector'], fine.inputs['Vector'])
    big = N.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 2.5; L.new(tc.outputs['Object'], big.inputs['Vector'])
    mx = N.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = .55; L.new(wv.outputs['Fac'], mx.inputs[0]); L.new(fine.outputs['Fac'], mx.inputs[2])
    mx2 = N.new('ShaderNodeMath'); mx2.operation = 'MULTIPLY_ADD'; mx2.inputs[1].default_value = .35; L.new(big.outputs['Fac'], mx2.inputs[0]); L.new(mx.outputs[0], mx2.inputs[2])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexc(dark), 1); cr.color_ramp.elements[1].color = (*hexc(light), 1)
    cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[1].position = 1.0
    L.new(mx2.outputs[0], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .06; bp.inputs['Distance'].default_value = .0004; L.new(fine.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

oakW = walnut_mat('oakW', '#74503A', '#38251B', 9)
oakFrame = walnut_mat('oakF', '#875838', '#432818', 20)

def limewash(name, a, b_):
    m = mat(name, rough=.95)
    N, L, b = nodes(m); tc = N.new('ShaderNodeTexCoord')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6; nz.inputs['Roughness'].default_value = .62
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexc(a), 1); cr.color_ramp.elements[1].color = (*hexc(b_), 1); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[1].position = .68
    L.new(nz.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    fn = N.new('ShaderNodeTexNoise'); fn.inputs['Scale'].default_value = 140; fn.inputs['Detail'].default_value = 8; L.new(tc.outputs['Object'], fn.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .1; bp.inputs['Distance'].default_value = .003; L.new(fn.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

wallM = limewash('wall', '#E2D6C4', '#EEE6D9')
wallL = limewash('wallL', '#E6DBCA', '#F1EADF')
ceilM = mat('ceil', hexc('#E9E2D6'), .95)
floorM = walnut_mat('floorW', '#8E6446', '#523422', 4)
rugM = mat('rug', hexc('#C3A378'), 1, sheen=.5)
N, L, b = nodes(rugM); tc = N.new('ShaderNodeTexCoord'); wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 140; wv.bands_direction = 'X'
L.new(tc.outputs['Object'], wv.inputs['Vector']); vo = N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value = 900; L.new(tc.outputs['Object'], vo.inputs['Vector'])
ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; L.new(wv.outputs['Fac'], ad.inputs[0]); L.new(vo.outputs['Fac'], ad.inputs[1])
bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .6; L.new(ad.outputs[0], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
silver = mat('silver', hexc('#D2D4D7'), .3, 1, aniso=.5)
standM = mat('standM', hexc('#BDBBB7'), .48, 1, aniso=.3)
spaceG = mat('spaceG', hexc('#3A3B3E'), .32, 1, aniso=.3)
glassBlk = mat('glassBlk', hexc('#060607'), .05, coat=1)
keyBlk = mat('keyBlk', hexc('#151516'), .55)
camBody = mat('camBody', hexc('#1A1A1B'), .55); bump(camBody, 1600, .08)
camGrip = mat('camGrip', hexc('#111111'), .8); bump(camGrip, 500, .5, kind='vor')
ribbed = mat('ribbed', hexc('#121212'), .7)
N, L, b = nodes(ribbed); tc = N.new('ShaderNodeTexCoord'); g = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], g.inputs[0])
at = N.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; L.new(g.outputs['X'], at.inputs[0]); L.new(g.outputs['Y'], at.inputs[1])
mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 60; L.new(at.outputs[0], mu.inputs[0])
si = N.new('ShaderNodeMath'); si.operation = 'SINE'; L.new(mu.outputs[0], si.inputs[0])
bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .0008; L.new(si.outputs[0], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
mugM = mat('mug', hexc('#E9E1D3'), .25, coat=.7); bump(mugM, 800, .04)
N, L, b = nodes(mugM); tc = N.new('ShaderNodeTexCoord'); vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 220; L.new(tc.outputs['Object'], vo.inputs['Vector'])
cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexc('#5A4A3A'), 1); cr.color_ramp.elements[1].color = (*hexc('#EAE2D4'), 1); cr.color_ramp.elements[0].position = .0; cr.color_ramp.elements[1].position = .06
L.new(vo.outputs['Distance'], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
coffee = mat('coffee', hexc('#2A160B'), .05, coat=1)
matBoard = mat('matB', hexc('#F3EEE4'), .9)
frameBlk = mat('frameBlk', hexc('#1B1A19'), .5); bump(frameBlk, 900, .05)
pictGlass = mat('pglass', (1, 1, 1), 0, trans=1, ior=1.5)
brassM = mat('brassM', hexc('#B8925A'), .28, 1)
linenSh = mat('linenSh', hexc('#EFE4D2'), .8, sss=.2, sheen=.5)

def rod(name, p1, p2, r, m, parent=None, v=24):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1
    o = cyl(name, r, d.length, (p1 + p2) / 2, m, v=v, bev=0, parent=parent)
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o


# ---------------------------------------------------------------- matières de l'atelier
wallM = limewash('wall', '#36373A', '#404145')
wallL = limewash('wallL', '#38393C', '#424347')
ceilM = mat('ceil', hexc('#CFCAC0'), .95)
floorM = mat('beton', hexc('#84817C'), .42, coat=.15, coatr=.3)
N, L_, b = nodes(floorM); tc = N.new('ShaderNodeTexCoord')
nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.3; nz.inputs['Detail'].default_value = 8; nz.inputs['Roughness'].default_value = .65; L_.new(tc.outputs['Object'], nz.inputs['Vector'])
cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexc('#62605C'), 1); cr.color_ramp.elements[1].color = (*hexc('#7A7773'), 1); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].position = .7
L_.new(nz.outputs['Fac'], cr.inputs['Fac']); L_.new(cr.outputs['Color'], b.inputs['Base Color'])
mr_ = N.new('ShaderNodeMapRange'); mr_.inputs['To Min'].default_value = .22; mr_.inputs['To Max'].default_value = .5; L_.new(nz.outputs['Fac'], mr_.inputs['Value']); L_.new(mr_.outputs['Result'], b.inputs['Roughness'])
jt = N.new('ShaderNodeTexBrick'); jt.offset = 0; jt.inputs['Scale'].default_value = 1; jt.inputs['Brick Width'].default_value = 2.2; jt.inputs['Row Height'].default_value = 2.2; jt.inputs['Mortar Size'].default_value = .0025
jt.inputs['Color1'].default_value = jt.inputs['Color2'].default_value = (1, 1, 1, 1); jt.inputs['Mortar'].default_value = (.25, .25, .25, 1)
mpj = N.new('ShaderNodeMapping'); mpj.inputs['Location'].default_value = (.55, .35, 0); L_.new(tc.outputs['Object'], mpj.inputs['Vector']); L_.new(mpj.outputs['Vector'], jt.inputs['Vector'])
mj = N.new('ShaderNodeMixRGB'); mj.blend_type = 'MULTIPLY'; mj.inputs['Fac'].default_value = 1; L_.new(cr.outputs['Color'], mj.inputs[1]); L_.new(jt.outputs['Color'], mj.inputs[2]); L_.new(mj.outputs['Color'], b.inputs['Base Color'])
fnb = N.new('ShaderNodeTexNoise'); fnb.inputs['Scale'].default_value = 55; fnb.inputs['Detail'].default_value = 8; L_.new(tc.outputs['Object'], fnb.inputs['Vector'])
bpf = N.new('ShaderNodeBump'); bpf.inputs['Strength'].default_value = .06; bpf.inputs['Distance'].default_value = .002; L_.new(fnb.outputs['Fac'], bpf.inputs['Height']); L_.new(bpf.outputs['Normal'], b.inputs['Normal'])
rugM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*hexc('#EDE8DC'), 1)
acier = mat('acier', hexc('#151515'), .5, .6); bump(acier, 700, .04)
mugM = mat('mug2', hexc('#EDE8DC'), .3, coat=.5)
laiton = mat('laiton', hexc('#B8935A'), .32, 1, aniso=.3)
potM = mat('potM', hexc('#161616'), .7); bump(potM, 500, .08)

# ---------------------------------------------------------------- la pièce
plane('floor', 9, 9, (0, 0, 0), floorM, rot=(0, 0, 0))
box('wall_back', 7, .1, 3.2, (.5, WALL + .05, 1.6), wallM, 0)
box('skirt', 7, .012, .07, (.5, WALL - .006, .035), acier, .001)
WX, WY0, WY1, WZ0, WZ1 = -1.5, -1.62, .3, .8, 2.55
NI = .26  # profondeur de l'embrasure
def lw(name, y0, y1, z0, z1):
    box(name, NI + .06, y1 - y0, z1 - z0, (WX - (NI + .06) / 2, (y0 + y1) / 2, (z0 + z1) / 2), wallL, 0)
lw('lw_a', -3.6, WY0, 0, 3.2); lw('lw_b', WY1, WALL + .1, 0, 3.2); lw('lw_c', WY0, WY1, 0, WZ0); lw('lw_d', WY0, WY1, WZ1, 3.2)
box('ceiling', 7, 7, .1, (.5, -2.4, 3.2), ceilM, 0)
box('skirt_l', .012, WALL + 3.6, .07, (WX + .006, (WALL - 3.6) / 2, .035), acier, .001)
# verrière d'atelier : cadre et petits bois en acier noir
fy, fz = (WY0 + WY1) / 2, (WZ0 + WZ1) / 2
VX = WX - NI + .03
NV_, NH_ = 5, 3
for k in range(NV_ + 1):
    y = WY0 + (WY1 - WY0) * k / NV_; e = .05 if k in (0, NV_) else .038
    box('vv%d' % k, .05, e, WZ1 - WZ0, (VX, min(max(y, WY0 + e / 2), WY1 - e / 2), fz), acier, .002)
for k in range(NH_ + 1):
    z = WZ0 + (WZ1 - WZ0) * k / NH_; e = .05 if k in (0, NH_) else .038
    box('vh%d' % k, .05, WY1 - WY0, e, (VX, fy, min(max(z, WZ0 + e / 2), WZ1 - e / 2)), acier, .002)
box('sill', NI + .06, WY1 - WY0 + .02, .03, (WX - NI / 2 + .02, fy, WZ0 - .005), acier, .003)
g = plane('pane', WY1 - WY0, WZ1 - WZ0, (VX, fy, fz), glass, rot=(math.pi / 2, 0, math.pi / 2)); g.visible_shadow = False; g.visible_diffuse = False; g.visible_volume_scatter = False
bpy.ops.object.light_add(type='AREA', location=(VX + .03, fy, fz)); po = bpy.context.object; po.data.shape = 'RECTANGLE'
po.data.size = WY1 - WY0; po.data.size_y = WZ1 - WZ0; po.rotation_euler = (0, math.radians(90), 0); po.data.cycles.is_portal = True
# tapis de laine : nappe dense légèrement ondulée, bord arrondi, un pli près d'un angle, liseré ton sur ton
from mathutils import noise as _nz
RW_, RD_ = 2.6, 1.9
me = bpy.data.meshes.new('rug'); bm = bmesh.new(); nx_, ny_ = 260, 190; vs_ = []
for j in range(ny_ + 1):
    row = []
    for i in range(nx_ + 1):
        x = -RW_ / 2 + RW_ * i / nx_; y = -RD_ / 2 + RD_ * j / ny_
        e = min(x + RW_ / 2, RW_ / 2 - x, y + RD_ / 2, RD_ / 2 - y)
        h = .013 * min(1, e / .014) ** .5 + .0016 * _nz.noise(Vector((x * 1.7, y * 1.7, 0))) + .0007 * _nz.noise(Vector((x * 9, y * 9, 3)))
        dd = math.hypot(x - 1.0, y + .72); h += .007 * math.exp(-(dd / .3) ** 2) * math.sin(x * 8 + y * 5) ** 2
        row.append(bm.verts.new((x, y, max(h, .0004))))
    vs_.append(row)
for j in range(ny_):
    for i in range(nx_): bm.faces.new((vs_[j][i], vs_[j][i + 1], vs_[j + 1][i + 1], vs_[j + 1][i]))
bm.to_mesh(me); bm.free(); rg = ob('rug', me); rg.location = (0, -.35, 0); [setattr(p_, 'use_smooth', True) for p_ in me.polygons]
laine = mat('laine', hexc('#E9E3D6'), 1, sheen=.7); rg.data.materials.append(laine)
N, L_, b = nodes(laine); tc = N.new('ShaderNodeTexCoord')
h1 = N.new('ShaderNodeTexNoise'); h1.inputs['Scale'].default_value = 380; h1.inputs['Detail'].default_value = 4; L_.new(tc.outputs['Object'], h1.inputs['Vector'])
h2 = N.new('ShaderNodeTexNoise'); h2.inputs['Scale'].default_value = 2.2; h2.inputs['Detail'].default_value = 5; L_.new(tc.outputs['Object'], h2.inputs['Vector'])
c1 = N.new('ShaderNodeValToRGB'); c1.color_ramp.elements[0].color = (*hexc('#E4DDCD'), 1); c1.color_ramp.elements[1].color = (*hexc('#F7F3EA'), 1); c1.color_ramp.elements[0].position = .3; c1.color_ramp.elements[1].position = .7; L_.new(h1.outputs['Fac'], c1.inputs['Fac'])
c2 = N.new('ShaderNodeMapRange'); c2.inputs['To Min'].default_value = .88; c2.inputs['To Max'].default_value = 1.04; L_.new(h2.outputs['Fac'], c2.inputs['Value'])
sx_ = N.new('ShaderNodeSeparateXYZ'); L_.new(tc.outputs['Object'], sx_.inputs['Vector'])
def _bord(sock, demi):
    a_ = N.new('ShaderNodeMath'); a_.operation = 'ABSOLUTE'; L_.new(sock, a_.inputs[0]); s_ = N.new('ShaderNodeMath'); s_.operation = 'SUBTRACT'; s_.inputs[0].default_value = demi; L_.new(a_.outputs[0], s_.inputs[1]); return s_.outputs[0]
mn_ = N.new('ShaderNodeMath'); mn_.operation = 'MINIMUM'; L_.new(_bord(sx_.outputs['X'], RW_ / 2), mn_.inputs[0]); L_.new(_bord(sx_.outputs['Y'], RD_ / 2), mn_.inputs[1])
d1 = N.new('ShaderNodeMath'); d1.operation = 'SUBTRACT'; d1.inputs[1].default_value = .13; L_.new(mn_.outputs[0], d1.inputs[0]); d2 = N.new('ShaderNodeMath'); d2.operation = 'ABSOLUTE'; L_.new(d1.outputs[0], d2.inputs[0])
d3 = N.new('ShaderNodeMath'); d3.operation = 'LESS_THAN'; d3.inputs[1].default_value = .011; L_.new(d2.outputs[0], d3.inputs[0])
ml_ = N.new('ShaderNodeMapRange'); ml_.inputs['To Min'].default_value = 1; ml_.inputs['To Max'].default_value = .74; L_.new(d3.outputs[0], ml_.inputs['Value'])
m1 = N.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'; L_.new(c2.outputs['Result'], m1.inputs[0]); L_.new(ml_.outputs['Result'], m1.inputs[1])
mc_ = N.new('ShaderNodeMixRGB'); mc_.blend_type = 'MULTIPLY'; mc_.inputs['Fac'].default_value = 1; L_.new(c1.outputs['Color'], mc_.inputs[1]); L_.new(m1.outputs[0], mc_.inputs[2]); L_.new(mc_.outputs['Color'], b.inputs['Base Color'])
w1 = N.new('ShaderNodeTexWave'); w1.bands_direction = 'X'; w1.inputs['Scale'].default_value = 150; w1.inputs['Distortion'].default_value = 1.5; L_.new(tc.outputs['Object'], w1.inputs['Vector'])
w2 = N.new('ShaderNodeTexWave'); w2.bands_direction = 'Y'; w2.inputs['Scale'].default_value = 150; w2.inputs['Distortion'].default_value = 1.5; L_.new(tc.outputs['Object'], w2.inputs['Vector'])
wa = N.new('ShaderNodeMath'); wa.operation = 'MULTIPLY'; L_.new(w1.outputs['Fac'], wa.inputs[0]); L_.new(w2.outputs['Fac'], wa.inputs[1])
wb = N.new('ShaderNodeMath'); wb.operation = 'ADD'; L_.new(wa.outputs[0], wb.inputs[0]); L_.new(h1.outputs['Fac'], wb.inputs[1])
bpr_ = N.new('ShaderNodeBump'); bpr_.inputs['Strength'].default_value = .9; bpr_.inputs['Distance'].default_value = .004; L_.new(wb.outputs[0], bpr_.inputs['Height']); L_.new(bpr_.outputs['Normal'], b.inputs['Normal'])

# ---------------------------------------------------------------- table : plateau noyer, piètement acier noir
DW, DD, DT = 1.9, .82, .036
DY = .12
box('desk_top', DW, DD, DT, (0, DY, YB - DT / 2), oakW, .004, seg=3)
for sx in (-1, 1):
    for sy in (-1, 1):
        box('leg%d%d' % (sx, sy), .03, .03, YB - DT, (sx * (DW / 2 - .07), DY + sy * (DD / 2 - .07), (YB - DT) / 2), acier, .002)
    box('trav%d' % sx, .03, DD - .14, .03, (sx * (DW / 2 - .07), DY, YB - DT - .015), acier, .002)
box('trav_b', DW - .14, .03, .03, (0, DY + DD / 2 - .07, YB - DT - .015), acier, .002)
# ---------------------------------------------------------------- WEB : 27" display on aluminium stand
mon = empty('mon', (-.02, DY + .22, YB))
box('mon_foot', .19, .2, .007, (0, 0, .0035), spaceG, .0035, seg=4, parent=mon)
arm = box('mon_arm', .17, .012, .31, (0, .045, .155), spaceG, .004, rot=(math.radians(-14), 0, 0), parent=mon)
pnl = empty('mon_panel', (0, -.0, .375), (math.radians(-5), 0, 0)); pnl.parent = mon
box('mon_case', .623, .022, .362, (0, .004, 0), spaceG, .006, seg=4, parent=pnl)
box('mon_glass', .619, .004, .358, (0, -.008, 0), glassBlk, .003, parent=pnl)
desk_tex = '/tmp/rd/desk.png'
scr = plane('mon_screen', .597, .336, (0, -.0102, .0), img_mat('scr', desk_tex, emis=1.25), rot=(math.pi / 2, 0, 0), parent=pnl)
zone(mon, 'web')
cv = bpy.data.curves.new('cable', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = .0028; sp = cv.splines.new('BEZIER'); sp.bezier_points.add(2)
sp.bezier_points.add(6)
for p, co in zip(sp.bezier_points, [(-.02, DY + .29, YB + .24), (.02, DY + .33, YB + .03), (.05, .47, YB + .003), (.075, .507, YB - .016), (.1, WALL - .012, YB - .1), (.16, WALL - .012, .42), (.45, WALL - .014, .4), (.6, WALL - .03, .36), (.66, WALL - .05, .318)]): p.co = co; p.handle_left_type = p.handle_right_type = 'AUTO'
cab = ob('cable', cv); cab.data.materials.append(blackM); cab.hide_render = True
# desk pad (leather, warm)
leather = mat('leather', hexc('#1B1A19'), .5, sheen=.2); bump(leather, 400, .12)
box('deskmat', .8, .34, .003, (.06, -.02, YB + .0015), leather, .0015)
# keyboard : aluminium, white keys
kb = empty('kb', (-.05, -.02, YB + .003), (0, 0, math.radians(1)))
KC = 19; kw = .0223 * KC + .012
box('kb_body', kw, .118, .007, (0, 0, .0035), spaceG, .0028, parent=kb)
for r in range(5):
    for c in range(KC):
        if c in (14,): continue
        if r == 4 and 3 < c < 9:
            if c == 4: box('key_sp', .108, .0175, .004, (-kw / 2 + .006 + .0223 * 6.5, .043 - 4 * .0215, .009), keyBlk, .0013, parent=kb)
            continue
        box('key%d_%d' % (r, c), .0193, .0175, .004, (-kw / 2 + .0172 + c * .0223, .043 - r * .0215, .009), keyBlk, .0013, seg=2, parent=kb)
zone(kb, 'web')
tpd = empty('trackpad', (.29, -.025, YB), (0, 0, math.radians(1)))
box('tp_base', .16, .115, .0045, (0, 0, .00225), spaceG, .002, parent=tpd)
box('tp_top', .157, .112, .0016, (0, 0, .0052), mat('tpw', hexc('#2A2A2C'), .22, coat=.4), .0015, parent=tpd)
zone(tpd, 'web')
# laptop (space grey aluminium, black bezel)
lap = empty('laptop', (.64, -.05, YB), (0, 0, math.radians(18)))
box('lap_base', .312, .221, .0105, (0, 0, .00525), spaceG, .004, seg=4, parent=lap)
box('lap_well', .275, .105, .0008, (0, .03, .0106), keyBlk, .0004, parent=lap)
for r in range(6):
    for c in range(14):
        box('lk%d_%d' % (r, c), .0165, .0145 if r else .008, .0012, (-.1235 + c * .019, .074 - r * .0168, .0112), keyBlk, .0006, seg=1, parent=lap)
box('lap_pad', .14, .085, .0004, (0, -.062, .0107), spaceG, .0003, parent=lap)
lid = empty('lid', (0, .11, .0105), (math.radians(-16), 0, 0)); lid.parent = lap
box('lap_lid', .312, .006, .215, (0, .003, .1075), spaceG, .003, seg=3, parent=lid)
box('lap_bezel', .304, .0008, .207, (0, -.0004, .1075), glassBlk, .0006, parent=lid)
plane('lap_scr', .292, .19, (0, -.001, .108), img_mat('lr', '/tmp/rd/lap_outil.png', emis=1.1), parent=lid)
box('lap_notch', .03, .0006, .008, (0, -.0012, .207), glassBlk, .002, parent=lid)
zone(lap, 'outils')
# ---------------------------------------------------------------- PHOTO : full-frame mirrorless + 24-70, prime lens, gallery wall
cam_o = empty('camera', (-.56, .0, YB), (0, 0, math.radians(-34)))
box('cb_main', .127, .046, .074, (0, .008, .042), camBody, .008, seg=4, parent=cam_o)
box('cb_grip', .036, .068, .084, (.047, -.004, .047), camGrip, .014, seg=5, parent=cam_o)
box('cb_top', .124, .044, .012, (0, .009, .084), camBody, .005, parent=cam_o)
evf = box('cb_evf', .056, .046, .02, (-.012, .01, .092), camBody, .0095, seg=6, parent=cam_o)
box('cb_eye', .034, .012, .016, (-.012, .036, .093), camGrip, .006, parent=cam_o)
cyl('cb_mode', .011, .011, (-.048, .01, .0965), ribbed, parent=cam_o)
cyl('cb_dial1', .0095, .007, (.032, .022, .094), ribbed, parent=cam_o)
cyl('cb_dial2', .0105, .008, (.05, .008, .094), ribbed, parent=cam_o)
cyl('cb_shut', .0065, .004, (.05, -.02, .0915), silver, parent=cam_o)
cyl('cb_shutr', .009, .003, (.05, -.02, .0895), camBody, parent=cam_o)
cyl('cb_c1', .005, .004, (.026, -.002, .0915), camBody, parent=cam_o)
cyl('cb_mount', .03, .006, (-.01, -.018, .042), silver, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_base', .039, .02, (-.01, -.031, .042), camBody, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_zoom', .042, .045, (-.01, -.064, .042), ribbed, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_mid', .0415, .015, (-.01, -.094, .042), camBody, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_focus', .042, .028, (-.01, -.115, .042), ribbed, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_front', .043, .016, (-.01, -.137, .042), camBody, rot=(math.pi / 2, 0, 0), parent=cam_o)
cyl('ln_glass', .036, .002, (-.01, -.1452, .042), lensglass, rot=(math.pi / 2, 0, 0), bev=0, parent=cam_o)
cyl('ln_ring', .0435, .0025, (-.01, -.13, .042), mat('lnred', hexc('#1C1C1D'), .4), rot=(math.pi / 2, 0, 0), parent=cam_o)
zone(cam_o, 'photo')

# galerie : rangée stricte de tirages encadrés (cadre noir fin, marie-louise beige), alignée en haut et en bas
GZ = 1.70
def cadre(name, cx, cz, W_, H_, img, iw, ih):
    e = empty(name, (cx, WALL, cz)); t = .014; d = .028
    for nm, (x, z, w, h) in {'t': (0, H_ / 2 - t / 2, W_, t), 'b': (0, -H_ / 2 + t / 2, W_, t), 'l': (-W_ / 2 + t / 2, 0, t, H_), 'r': (W_ / 2 - t / 2, 0, t, H_)}.items():
        box(name + nm, w, d, h, (x, -d / 2, z), frameBlk, .0012, parent=e)
    box(name + '_mb', W_ - .02, .004, H_ - .02, (0, -.012, 0), matBoard, 0, parent=e)
    plane(name + '_img', iw, ih, (0, -.0146, 0), img_mat(name + 'im', img, .5), parent=e)
    gl_ = plane(name + '_gl', W_ - .026, H_ - .026, (0, -.021, 0), pictGlass, parent=e); gl_.visible_shadow = False
    return e
gal = empty('gallery')
for i, (n, cx, cz, W_, H_, iw, ih) in enumerate([('franglish-5', -.715, GZ, .34, .46, .25, .3333), ('philippe-katerine-6', -.215, GZ, .56, .46, .42, .356),
        ('kemmler-2', .285, GZ + .1225, .34, .215, .255, .17), ('pub-eucalyptus-4', .285, GZ - .1225, .34, .215, .255, .17), ('la-fouine-7', .675, GZ, .34, .46, .25, .3333)]):
    cadre('cad%d' % i, cx, cz, W_, H_, '/tmp/rd/dib_%s.jpg' % n, iw, ih).parent = gal
zone(gal, 'photo')
# appliques à tableau en laiton ; elles s'allument avec l'enseigne
neon_on = {'0': False, '1': True}.get(os.environ.get('NEON_ON', ''), True)
NJ = MOMENT in ('jour', 'matin')
for k, x in enumerate((-.5, .42)):
    ap_ = empty('applique%d' % k, (x, WALL, GZ + .33))
    cyl('apq_bar%d' % k, .011, .56, (0, -.13, 0), laiton, rot=(0, math.pi / 2, 0), v=24, parent=ap_)
    for sg in (-1, 1):
        rod('apq_bras%d%d' % (k, sg > 0), (sg * .2, 0, -.02), (sg * .2, -.13, 0), .004, laiton, parent=ap_)
        cyl('apq_pla%d%d' % (k, sg > 0), .016, .006, (sg * .2, -.003, -.02), laiton, rot=(math.pi / 2, 0, 0), v=24, parent=ap_)
    if neon_on:
        box('apq_led%d' % k, .52, .006, .002, (0, -.13, -.0115), emis('apqE%d' % k, (1, .8, .58), 3 if NJ else 6), 0, parent=ap_)
        bpy.ops.object.light_add(type='AREA', location=(x, WALL - .13, GZ + .315)); al_ = bpy.context.object; al_.data.shape = 'RECTANGLE'; al_.data.size = .5; al_.data.size_y = .02
        al_.rotation_euler = (math.radians(-22), 0, 0); al_.data.energy = 5 if NJ else 9; al_.data.color = (1, .8, .58); al_.data.spread = math.radians(120); al_.visible_camera = False
# a few loose prints next to the camera
for i, (n, dx, dy, a) in enumerate([('genezio-7', 0, 0, 8), ('philippe-katerine-2', .03, .012, -6), ('helena-7', .06, -.006, 15)]):
    sheet('loose%d' % i, .1, .125, .0004, (-.47 + dx, -.2 + dy, YB + .0006 + i * .0005), img_mat('lp%d' % i, '/tmp/rd/dib_%s.jpg' % n, .5), rot=(0, 0, math.radians(a)), edge=paper)
    zone(bpy.data.objects['loose%d' % i], 'photo')

# ---------------------------------------------------------------- CULTURE : brochures de saison de face sur une tablette acier, affiche encadrée posée au sol
TX_, TZ_ = 1.45, 1.2
box('tablette', .64, .11, .01, (TX_, WALL - .055, TZ_), acier, .002)
box('tablette_r', .64, .006, .022, (TX_, WALL - .107, TZ_ + .011), acier, .002)
cul = empty('culture', (TX_, WALL, TZ_ + .005))
for i, (im_, dx, w, h) in enumerate([('cult_a.jpg', -.19, .2, .25), ('cult_b.jpg', .03, .2, .2747)]):
    br_ = empty('broch%d' % i, (dx, -.07, 0), (math.radians(9), 0, 0)); br_.parent = cul
    box('broch%d_c' % i, w, .004, h, (0, 0, h / 2), paper, .0006, parent=br_)
    plane('broch%d_i' % i, w - .0006, h - .0006, (0, -.0022, h / 2), img_mat('brm%d' % i, '/tmp/rd/' + im_, .45), parent=br_)
zone(cul, 'graph')
# console basse sous la tablette : noyer et acier noir, pile de brochures, vase, boîtes
CX_ = TX_; CW_, CD_, CH_ = .9, .34, .46
box('cons_top', CW_, CD_, .028, (CX_, WALL - CD_ / 2 - .01, CH_ - .014), oakW, .003)
box('cons_bas', CW_ - .05, CD_ - .04, .012, (CX_, WALL - CD_ / 2 - .01, .14), acier, .002)
for sx in (-1, 1):
    for sy in (-1, 1): box('cons_p%d%d' % (sx, sy), .02, .02, CH_ - .028, (CX_ + sx * (CW_ / 2 - .03), WALL - CD_ / 2 - .01 + sy * (CD_ / 2 - .03), (CH_ - .028) / 2), acier, .0015)
pil = empty('pile', (CX_ - .2, WALL - .19, CH_)); pil.parent = None
for k in range(6):
    box('pile%d' % k, .2, .25, .0045, (random.uniform(-.004, .004), random.uniform(-.004, .004), .0023 + k * .0046), paper, .0005, rot=(0, 0, math.radians(random.uniform(-2.5, 2.5))), parent=pil)
plane('pile_img', .2, .25, (0, 0, .0281), img_mat('pilm', '/tmp/rd/cult_a.jpg', .45), rot=(0, 0, math.radians(1.5)), parent=pil)
zone(pil, 'graph')
vaseN = mat('vaseN', hexc('#C9C1B1'), .6); bump(vaseN, 260, .08)
vs2 = empty('vase', (CX_ + .22, WALL - .16, CH_))
cyl('vase_c', .06, .2, (0, 0, .1), vaseN, r2=.085, v=64, bev=.006, parent=vs2); cyl('vase_col', .03, .05, (0, 0, .225), vaseN, r2=.036, v=48, bev=.003, parent=vs2)
for k, (c, w) in enumerate([('#1A1918', .3), ('#C9C2B3', .3)]):
    box('cons_bt%d' % k, w, .24, .15, (CX_ - .17 + k * .34, WALL - CD_ / 2 - .01, .146 + .075), mat('btm%d' % k, hexc(c), .7), .004)
# FILL : la boîte d'archives lavande, seule couleur de la pièce
fb = empty('fill', (TX_ + .21, WALL - .058, TZ_ + .005))
box('fill_box', .19, .095, .1, (0, 0, .05), lav, .003, parent=fb)
box('fill_lid', .194, .099, .028, (0, 0, .088), lav, .003, parent=fb)
plane('fill_lbl', .09, .03, (0, -.0478, .04), img_mat('fl', '/tmp/rd/fill.png', .6), parent=fb)
zone(fb, 'fill')
# ---------------------------------------------------------------- FILL box, CONTACT phone
ph = empty('phone', (.2, .2, YB), (0, 0, math.radians(-16)))
box('ph_body', .0715, .147, .0082, (0, 0, .0041), spaceG, .007, seg=4, parent=ph)
box('ph_glass', .069, .1445, .0006, (0, 0, .0083), glassBlk, .006, parent=ph)
plane('ph_scr', .064, .139, (0, 0, .0088), img_mat('phs', '/tmp/rd/phone.png', emis=1.2), rot=(0, 0, 0), parent=ph)
zone(ph, 'contact')

cdv = sheet('carte', .085, .055, .0006, (.34, .13, YB + .0008), img_mat('cdv', '/tmp/rd/carte.png', .6), rot=(0, 0, math.radians(14)), edge=paper)
zone(cdv, 'contact')
# mug of coffee
mg_ = empty('mug', (-.34, .09, YB))
mm = cyl('mug_b', .04, .092, (0, 0, .046), mugM, v=64, bev=.002, parent=mg_, cap=False)
mm.modifiers.new('s', 'SOLIDIFY').thickness = .004
cyl('coffee', .0365, .002, (0, 0, .076), coffee, v=64, bev=0, parent=mg_)
cyl('mug_bot', .038, .006, (0, 0, .003), mugM, v=64, parent=mg_)
bpy.ops.mesh.primitive_torus_add(major_radius=.025, minor_radius=.0065, location=(.045, 0, .048), rotation=(math.pi / 2, 0, 0)); hd_ = bpy.context.object; hd_.data.materials.append(mugM); hd_.parent = mg_; hd_.scale = (.8, 1, 1.05)
for p in hd_.data.polygons: p.use_smooth = True
zone(mg_, 'tasse')

# trois livres d'art
y0 = YB
for i, (w, d, h, c) in enumerate([(.31, .24, .034, '#1A1918'), (.28, .22, .026, '#E6E0D3'), (.25, .2, .03, '#3A3836')]):
    box('bk%d' % i, w, d, h, (-.8, .34, y0 + h / 2), mat('bkm%d' % i, hexc(c), .6), .003, rot=(0, 0, math.radians(5 - i * 4)))
    y0 += h
# lampe de table : pied noir, tige laiton, abat-jour noir
lamp = empty('lamp', (-.5, .42, YB))
cyl('lamp_base', .075, .014, (0, 0, .007), acier, v=64, bev=.003, parent=lamp)
cyl('lamp_stem', .007, .34, (0, 0, .184), laiton, v=24, parent=lamp)
hd = empty('lamp_head', (0, 0, .37)); hd.parent = lamp
sh_ = cyl('lamp_shade', .12, .1, (0, 0, 0), mat('abatj', hexc('#131313'), .45), r2=.05, v=96, bev=0, parent=hd, cap=False); sh_.modifiers.new('s', 'SOLIDIFY').thickness = .003
cyl('lamp_cap', .052, .006, (0, 0, .051), laiton, v=64, parent=hd)
inner = emis('bulb', (1, .8, .58), 30 if LAMPE else 0)
cyl('lamp_bulb', .026, .04, (0, 0, -.01), inner if LAMPE else mat('opale', hexc('#EFE9DD'), .3), parent=hd)
zone(lamp, 'lampe')
if LAMPE:
    bpy.ops.object.light_add(type='POINT', location=(0, 0, -.02)); pl = bpy.context.object; pl.parent = hd; pl.data.energy = 16; pl.data.color = (1, .76, .5); pl.data.shadow_soft_size = .03

# enseigne : lettres découpées beige, décollées du mur et rétroéclairées en blanc chaud. Elle tient lieu de titre à la bannière.
# NEON=x,z,corps la déplace ; NEON_ON=0 l'éteint (arrivée, fichiers « -n »), NEON_E et NEON_C règlent le halo.
NX, NZ, NS = [float(v) for v in os.environ.get('NEON', '-.02,2.27,.15' if os.environ.get('PORTRAIT') else '1.45,1.76,.125').split(',')]
NK = NS / .125
FN_ = bpy.data.fonts.load('/tmp/rd/br.ttf')
bpy.ops.object.text_add(location=(NX, WALL - .04, NZ), rotation=(math.pi / 2, 0, 0)); tx = bpy.context.object; tx.name = 'neon'
tx.data.body = 'Studio ES'; tx.data.font = FN_; tx.data.size = NS; tx.data.align_x = 'CENTER'; tx.data.extrude = .009; tx.data.bevel_depth = .0008
tx.data.materials.append(mat('enseigne', hexc('#EFEBE0'), .42))
zone(tx, 'neon')
if neon_on:
    NC_ = tuple(float(v) for v in os.environ.get('NEON_C', '1,.8,.6').split(',')); NE_ = float(os.environ.get('NEON_E', {'jour': 5, 'matin': 5}.get(MOMENT, 8)))
    bpy.ops.object.text_add(location=(NX, WALL - .026, NZ), rotation=(math.pi / 2, 0, 0)); th_ = bpy.context.object; th_.name = 'neon_halo'
    th_.data.body = 'Studio ES'; th_.data.font = FN_; th_.data.size = NS; th_.data.align_x = 'CENTER'; th_.data.offset = -.004
    th_.data.materials.append(emis('halo', NC_, NE_)); ZONES['neon_halo'] = 'neon'; th_.visible_camera = False
    bpy.ops.object.light_add(type='AREA', location=(NX, WALL - .028, NZ + NS * .36)); nl = bpy.context.object; nl.data.shape = 'RECTANGLE'; nl.data.size = NS * 4.6; nl.data.size_y = NS * .7
    nl.rotation_euler = (math.radians(90), 0, 0); nl.data.energy = (1.1 if NJ else 1.6) * NK; nl.data.color = NC_; nl.visible_camera = False

# accréditations de festival suspendues à une patère
pat = empty('patere', (-1.2, WALL, 1.86))
cyl('pat_r', .02, .006, (0, -.003, 0), laiton, rot=(math.pi / 2, 0, 0), v=32, parent=pat)
cyl('pat_p', .008, .05, (0, -.028, 0), laiton, rot=(math.pi / 2, 0, 0), v=24, parent=pat)
cyl('pat_b', .013, .008, (0, -.054, 0), laiton, rot=(math.pi / 2, 0, 0), v=24, parent=pat)
ruban = mat('ruban', hexc('#161616'), .8)
for i, (dx, ln, a) in enumerate([(-.035, .3, 4), (.04, .36, -3)]):
    bd = empty('badge%d' % i, (0, -.03 - i * .006, 0), (0, math.radians(a), 0)); bd.parent = pat
    box('bd_r%d' % i, .016, .0012, ln, (dx, 0, -ln / 2), ruban, .0003, parent=bd)
    sheet('bd_c%d' % i, .075, .105, .0008, (dx, 0, -ln - .05), img_mat('bdm%d' % i, '/tmp/rd/badge%d.png' % i, .4), edge=paper, parent=bd)
def glb(name, h, loc, rz=0, z=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath='/tmp/rd/old/' + name + '.glb')
    new = [o for o in bpy.data.objects if o not in before]
    roots = [o for o in new if o.parent is None]
    root = empty('g_' + name)
    for r in roots: r.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); mxv = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    s = h / (mxv.z - mn.z)
    root.scale = (s, s, s)
    ctr = (mn + mxv) / 2
    for r in roots: r.location -= Vector((ctr.x, ctr.y, mn.z))
    root.location = loc; root.rotation_euler = (0, 0, rz)
    return root
tea = mg_
def img_alpha(name, path, rough=.5):
    m = img_mat(name, path, rough); N_, L_, b_ = nodes(m)
    L_.new([n for n in N_ if n.type == 'TEX_IMAGE'][0].outputs['Alpha'], b_.inputs['Alpha']); return m
plane('lap_leg', .27, .1, (0, .032, .01245), img_alpha('lpl', '/tmp/rd/lap_leg.png', .5), rot=(0, 0, 0), parent=lap)
ZONES['lap_leg'] = 'outils'
def roughvar(m, lo, hi, sc=40):
    N_, L_, b_ = nodes(m); tc_ = N_.new('ShaderNodeTexCoord'); nz = N_.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = sc; nz.inputs['Detail'].default_value = 6
    L_.new(tc_.outputs['Object'], nz.inputs['Vector']); mr_ = N_.new('ShaderNodeMapRange'); mr_.inputs['From Min'].default_value = .35; mr_.inputs['From Max'].default_value = .75
    mr_.inputs['To Min'].default_value = lo; mr_.inputs['To Max'].default_value = hi; L_.new(nz.outputs['Fac'], mr_.inputs['Value']); L_.new(mr_.outputs['Result'], b_.inputs['Roughness'])
    if 'Coat Roughness' in b_.inputs:
        L_.new(mr_.outputs['Result'], b_.inputs['Coat Roughness'])
roughvar(glassBlk, .02, .16, 30); roughvar(silver, .25, .31, 25); roughvar(spaceG, .26, .42, 60); roughvar(oakW, .3, .5, 8); roughvar(leather, .45, .7, 20)
def cable(name, pts, r=.0022, m=None):
    cv_ = bpy.data.curves.new(name, 'CURVE'); cv_.dimensions = '3D'; cv_.bevel_depth = r; cv_.bevel_resolution = 3
    sp_ = cv_.splines.new('BEZIER'); sp_.bezier_points.add(len(pts) - 1)
    for p_, co in zip(sp_.bezier_points, pts): p_.co = co; p_.handle_left_type = p_.handle_right_type = 'AUTO'
    o = ob(name, cv_); o.data.materials.append(m or blackM); return o
strapM = mat('strap', hexc('#1B1A19'), .85); bump(strapM, 900, .25, kind='vor')
cvs = bpy.data.curves.new('cam_strap', 'CURVE'); cvs.dimensions = '3D'; cvs.extrude = .0105; cvs.twist_mode = 'Z_UP'; cvs.resolution_u = 24
sps = cvs.splines.new('BEZIER'); STP = [(-.067, .014, .072, 1.5708), (-.072, .028, .05, 1.0), (-.08, .05, .02, .3), (-.088, .085, .0035, 0), (-.07, .15, .0035, 0), (-.02, .19, .0035, 0),
    (.04, .185, .0035, 0), (.085, .13, .0035, 0), (.092, .07, .0035, 0), (.083, .042, .02, .3), (.074, .026, .05, 1.0), (.068, .014, .072, 1.5708)]
sps.bezier_points.add(len(STP) - 1)
for p_, (x, y, z, tl) in zip(sps.bezier_points, STP): p_.co = (x, y, z); p_.tilt = tl; p_.handle_left_type = p_.handle_right_type = 'AUTO'
st_o = ob('cam_strap', cvs); st_o.data.materials.append(strapM); st_o.parent = cam_o; st_o.modifiers.new('s', 'SOLIDIFY').thickness = .0016
for sg in (-1, 1):
    bpy.ops.mesh.primitive_torus_add(major_radius=.0045, minor_radius=.0009, location=(sg * .0665, .013, .075), rotation=(0, math.pi / 2, 0))
    rg_ = bpy.context.object; rg_.parent = cam_o; rg_.data.materials.append(silver)
    box('cb_lug%d' % (sg > 0), .006, .008, .01, (sg * .064, .013, .078), camBody, .002, parent=cam_o)
ZONES['cam_strap'] = 'photo'
# ================================================================ fauteuil de bureau : coque souple à côtes en cuir noir, flancs et piètement étoile en aluminium poli, accoudoirs
polish = mat('polish', hexc('#D6D8DB'), .14, 1)
cuirN = mat('cuirN', hexc('#141313'), .42, coat=.25, coatr=.35, sheen=.1)
N_, L_, b_ = nodes(cuirN); tc_ = N_.new('ShaderNodeTexCoord'); vo_ = N_.new('ShaderNodeTexVoronoi'); vo_.inputs['Scale'].default_value = 700; L_.new(tc_.outputs['Object'], vo_.inputs['Vector'])
bpv = N_.new('ShaderNodeBump'); bpv.inputs['Strength'].default_value = .18; bpv.inputs['Distance'].default_value = .0005; L_.new(vo_.outputs['Distance'], bpv.inputs['Height']); L_.new(bpv.outputs['Normal'], b_.inputs['Normal'])
chair = empty('chair', (.3, -.56, 0), (0, 0, math.radians(-18)))
PR = [(.25, .455), (.2, .468), (.06, .452), (-.1, .44), (-.19, .448), (-.24, .5), (-.262, .6), (-.282, .74), (-.3, .88), (-.312, .98)]   # profil (y, z) : assise puis dossier, l'avant vers +y
for _ in range(3):
    q = [PR[0]]
    for a_, b2 in zip(PR[:-1], PR[1:]): q += [(a_[0] * .75 + b2[0] * .25, a_[1] * .75 + b2[1] * .25), (a_[0] * .25 + b2[0] * .75, a_[1] * .25 + b2[1] * .75)]
    PR = q + [PR[-1]]
SL = [0]
for a_, b2 in zip(PR[:-1], PR[1:]): SL.append(SL[-1] + math.hypot(b2[0] - a_[0], b2[1] - a_[1]))
CWd = .5; NXc = 10
me = bpy.data.meshes.new('ch_coque'); bm = bmesh.new(); F_, B_ = [], []
for k, (y, z) in enumerate(PR):
    a_ = PR[max(0, k - 1)]; b2 = PR[min(len(PR) - 1, k + 1)]; ty, tz = b2[0] - a_[0], b2[1] - a_[1]; ln = math.hypot(ty, tz); ny, nz_ = tz / ln, -ty / ln   # normale côté assis
    th = .011 + .011 * abs(math.sin(math.pi * SL[k] / .052)) ** .55
    fin = min(1, SL[k] / .03, (SL[-1] - SL[k]) / .03) ** .5; th *= .35 + .65 * fin
    fr, bk = [], []
    for i in range(NXc + 1):
        u = i / NXc * 2 - 1; x = u * CWd / 2; cz_ = .028 * u * u; bord = (1 - abs(u) ** 6) * .6 + .4
        fr.append(bm.verts.new((x, y + ny * (th * bord + cz_), z + nz_ * (th * bord + cz_)))); bk.append(bm.verts.new((x, y + ny * (cz_ - th * bord), z + nz_ * (cz_ - th * bord))))
    F_.append(fr); B_.append(bk)
for k in range(len(PR) - 1):
    for i in range(NXc):
        bm.faces.new((F_[k][i], F_[k][i + 1], F_[k + 1][i + 1], F_[k + 1][i])); bm.faces.new((B_[k][i + 1], B_[k][i], B_[k + 1][i], B_[k + 1][i + 1]))
    bm.faces.new((F_[k][0], F_[k + 1][0], B_[k + 1][0], B_[k][0])); bm.faces.new((F_[k + 1][NXc], F_[k][NXc], B_[k][NXc], B_[k + 1][NXc]))
bm.faces.new(F_[0][::-1] + B_[0]); bm.faces.new(F_[-1] + B_[-1][::-1])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me); bm.free(); co_ = ob('ch_coque', me); co_.parent = chair; co_.data.materials.append(cuirN); [setattr(p_, 'use_smooth', True) for p_ in me.polygons]
co_.modifiers.new('sub', 'SUBSURF').levels = 1
def tube(name, pts, r, m, parent):
    cv_ = bpy.data.curves.new(name, 'CURVE'); cv_.dimensions = '3D'; cv_.bevel_depth = r; cv_.bevel_resolution = 4; cv_.use_fill_caps = True
    sp_ = cv_.splines.new('BEZIER'); sp_.bezier_points.add(len(pts) - 1)
    for p_, c_ in zip(sp_.bezier_points, pts): p_.co = c_; p_.handle_left_type = p_.handle_right_type = 'AUTO'
    o = ob(name, cv_); o.data.materials.append(m); o.parent = parent; return o
for sg in (-1, 1):
    xr = sg * (CWd / 2 + .006)
    tube('ch_flanc%d' % (sg > 0), [(xr, y + .0, z + .028 * 1.0 - .004) for (y, z) in PR[::6]] + [(xr, PR[-1][0], PR[-1][1] + .024)], .011, polish, chair)
    tube('ch_acc%d' % (sg > 0), [(xr, .1, .47), (xr + sg * .03, .13, .58), (xr + sg * .035, .05, .665), (xr + sg * .035, -.12, .67), (xr + sg * .02, -.235, .63), (xr, -.262, .58)], .0105, polish, chair)
    box('ch_man%d' % (sg > 0), .045, .2, .016, (xr + sg * .035, -.04, .688), cuirN, .007, seg=4, parent=chair)
for nm, (y, z) in {'a': (-.287, .76), 'b': (.12, .425), 'c': (-.14, .415)}.items(): rod('ch_trav' + nm, (-CWd / 2, y, z), (CWd / 2, y, z), .011, polish, parent=chair)
box('ch_meca', .16, .2, .045, (0, -.01, .395), blackM, .012, seg=4, parent=chair)
cyl('ch_col', .024, .2, (0, 0, .29), polish, v=40, parent=chair); cyl('ch_gaz', .03, .12, (0, 0, .17), blackM, v=40, parent=chair)
cyl('ch_hub', .038, .05, (0, 0, .1), polish, v=40, bev=.004, parent=chair)
for k in range(5):
    a = k * 2 * math.pi / 5 + .3; tip = Vector((math.cos(a) * .31, math.sin(a) * .31, .068))
    lg = rod('ch_leg%d' % k, (math.cos(a) * .02, math.sin(a) * .02, .095), tip, .014, polish, parent=chair); lg.scale = (1.5, .8, 1)
    cyl('ch_axe%d' % k, .006, .04, tip + Vector((0, 0, -.022)), polish, v=16, parent=chair)
    for sg in (-1, 1): cyl('ch_roue%d%d' % (k, sg > 0), .026, .016, tip + Vector((-math.sin(a) * sg * .013, math.cos(a) * sg * .013, -.042)), blackM, rot=(math.pi / 2, 0, a), v=32, bev=.004, parent=chair)
cyl('coaster', .052, .004, (-.34, .09, YB + .002), blackM, v=64)
mg_.location.z = YB + .004
box('mat_stitch', .78, .32, .0004, (.06, -.02, YB + .0032), mat('stitch', hexc('#34312E'), .6), .0002)
box('mat_stitch_in', .772, .312, .0005, (.06, -.02, YB + .00325), leather, .0002)
rubber = mat('rubberRib', hexc('#151515'), .75); N_, L_, b_ = nodes(rubber); tc_ = N_.new('ShaderNodeTexCoord')
grad = N_.new('ShaderNodeSeparateXYZ'); L_.new(tc_.outputs['Object'], grad.inputs['Vector'])
at_ = N_.new('ShaderNodeMath'); at_.operation = 'ARCTAN2'; L_.new(grad.outputs['Y'], at_.inputs[0]); L_.new(grad.outputs['X'], at_.inputs[1])
sn_ = N_.new('ShaderNodeMath'); sn_.operation = 'SINE'; ml_ = N_.new('ShaderNodeMath'); ml_.operation = 'MULTIPLY'; ml_.inputs[1].default_value = 90
L_.new(at_.outputs[0], ml_.inputs[0]); L_.new(ml_.outputs[0], sn_.inputs[0])
bpr = N_.new('ShaderNodeBump'); bpr.inputs['Strength'].default_value = .6; bpr.inputs['Distance'].default_value = .0008; L_.new(sn_.outputs[0], bpr.inputs['Height']); L_.new(bpr.outputs['Normal'], b_.inputs['Normal'])
satin = mat('lensSatin', hexc('#1C1C1D'), .42, coat=.2); bump(satin, 2000, .04)
alu = mat('lensMount', hexc('#C9CACC'), .25, 1)
def lens_stack(name, parts, loc, rot, front_glass=True, cap=False):
    """parts: list of (radius, height, material) from the mount upwards"""
    e = empty(name, loc, rot); z = 0
    for k, (r, h, m) in enumerate(parts):
        cyl('%s_p%d' % (name, k), r, h, (0, 0, z + h / 2), m, v=96, bev=min(.0012, h * .3), parent=e); z += h
    rf = parts[-1][0]
    if cap:
        cyl(name + '_cap', rf - .001, .007, (0, 0, z + .0035), rubber, v=96, bev=.0015, parent=e)
        cyl(name + '_capc', rf * .55, .0012, (0, 0, z + .0072), satin, v=64, bev=.0005, parent=e)
    elif front_glass:
        cyl(name + '_thr', rf - .0015, .003, (0, 0, z - .0015), alu, v=96, bev=.0003, parent=e)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rf * 1.3, location=(0, 0, z - rf * 1.3 + .004), segments=64, ring_count=32)
        dm_ = bpy.context.object; dm_.parent = e; dm_.data.materials.append(lensglass); [setattr(p, 'use_smooth', True) for p in dm_.data.polygons]
        bpy.ops.object.modifier_add(type='BOOLEAN'); bo = dm_.modifiers[-1]
        cutter = cyl(name + '_cut', rf - .0035, .02, (0, 0, z - .005), lensglass, v=96, bev=0, parent=e); cutter.hide_render = True; cutter.display_type = 'WIRE'
        bo.operation = 'INTERSECT'; bo.object = cutter
    zone(e, 'photo')
    return e

lens_stack('lensA', [(.0285, .011, rubber), (.03, .004, alu), (.0335, .018, satin), (.034, .022, rubber), (.034, .006, satin), (.0342, .007, satin)], (-.78, .08, YB), (0, 0, 0), cap=True)
lens_stack('lensB', [(.032, .012, rubber), (.0335, .004, alu), (.0385, .022, satin), (.039, .03, rubber), (.0385, .012, satin), (.04, .01, satin)], (-.87, -.03, YB), (0, 0, 0), cap=False)

# ================================================================ olivier en pot noir, près de la verrière
random.seed(5)
ol = empty('olivier', (-1.17, .12, 0))
cyl('ol_pot', .2, .4, (0, 0, .2), potM, r2=.17, v=64, bev=.004, parent=ol)
cyl('ol_terre', .185, .004, (0, 0, .385), mat('soil', hexc('#2B211A'), 1), v=48, bev=0, parent=ol)
ecorce = mat('ecorce', hexc('#5C5247'), .85); bump(ecorce, 60, .5, dist=.004)
def branche(name, pts, r0, r1):
    cv_ = bpy.data.curves.new(name, 'CURVE'); cv_.dimensions = '3D'; cv_.bevel_depth = 1; cv_.bevel_resolution = 3
    sp_ = cv_.splines.new('BEZIER'); sp_.bezier_points.add(len(pts) - 1)
    for k, (p_, co) in enumerate(zip(sp_.bezier_points, pts)):
        p_.co = co; p_.handle_left_type = p_.handle_right_type = 'AUTO'; p_.radius = r0 + (r1 - r0) * k / (len(pts) - 1)
    o = ob(name, cv_); o.data.materials.append(ecorce); o.parent = ol; return o
branche('ol_tronc', [(0, 0, .37), (.025, .01, .62), (-.02, .02, .86), (.01, 0, 1.02)], .024, .014)
feu = bpy.data.meshes.new('ol_feuilles'); bm = bmesh.new()
def feuille(p, d, ln):
    d = d.normalized(); s = d.cross(Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1)))).normalized() * ln * .13
    v = [bm.verts.new(p), bm.verts.new(p + d * ln * .5 + s), bm.verts.new(p + d * ln), bm.verts.new(p + d * ln * .5 - s)]; bm.faces.new(v).material_index = 1 if random.random() < .3 else 0
CC = Vector((0, 0, 1.22))
for k in range(17):
    a = k * 2.4; el = random.uniform(-.3, 1.15); rr = random.uniform(.24, .38)
    tip = CC + Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el) * .8)) * rr
    st = Vector((.0, .01, .9 + .012 * k)); mid = (st + tip) / 2 + Vector((0, 0, .05))
    branche('ol_b%d' % k, [tuple(st), tuple(mid), tuple(tip)], .009, .0025)
    for j in range(105):
        t = random.uniform(.25, 1.05); p = st.lerp(mid, t * 2) if t < .5 else mid.lerp(tip, t * 2 - 1)
        p = p + Vector((random.gauss(0, .035), random.gauss(0, .035), random.gauss(0, .035)))
        d = (p - CC) + Vector((random.uniform(-.2, .2), random.uniform(-.2, .2), random.uniform(-.1, .3)))
        feuille(p, d, random.uniform(.03, .048))
bm.to_mesh(feu); bm.free(); fo = ob('ol_feuilles', feu); fo.parent = ol
fo.data.materials.append(mat('feuO', hexc('#5E6E4B'), .5, sheen=.2)); fo.data.materials.append(mat('feuA', hexc('#8F9A84'), .55, sheen=.3))
cyl('ol_soucoupe', .215, .012, (0, 0, .006), potM, v=64, bev=.003, parent=ol)
