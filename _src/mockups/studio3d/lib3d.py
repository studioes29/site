"""Prises de vue 3D des supports imprimés (Blender Cycles, pip install bpy) : une seule lumière et une seule matière pour tous les projets.
Unité : le décimètre (un A5 fait 1,48 × 2,10). Les pages sont de vraies feuilles : épaisseur, pli, courbe, carton mat à grain fin.
Voir LISEZMOI.md dans ce dossier."""
import bpy, math, os, random
from mathutils import Vector

def scene(w, h, spp=96, expo=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.transmission_bounces = 2; c.caustics_reflective = c.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = expo
    s.render.image_settings.file_format = 'PNG'; s.render.film_transparent = False; s.render.threads_mode = 'AUTO'
    return s

def lin(hexa):
    v = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in v) + (1,)

def _mat(nom):
    m = bpy.data.materials.new(nom); m.use_nodes = True; n = m.node_tree.nodes; b = n['Principled BSDF']; return m, m.node_tree, n, b

def papier(img=None, coul='#FFFFFF', rug=.5, grain=.035, ech=150, spec=.32):
    """Papier couché mat : l'image imprimée, un grain très fin, un reflet large et doux."""
    m, t, n, b = _mat('papier'); L = t.links
    if img:
        i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.abspath(img), check_existing=True); i.interpolation = 'Cubic'; i.extension = 'EXTEND'
        L.new(i.outputs[0], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = lin(coul)
    b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = spec
    if grain:
        c = n.new('ShaderNodeTexCoord'); z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = ech; z.inputs['Detail'].default_value = 3
        u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = grain; u.inputs['Distance'].default_value = .01
        L.new(c.outputs['Object'], z.inputs['Vector']); L.new(z.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    return m

def fond(coul, taille=40, grain=.22, rug=.85):
    """La table : un grand carton mat teinté, avec une fibre visible en lumière rasante."""
    m, t, n, b = _mat('fond'); L = t.links; b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = .15
    c = n.new('ShaderNodeTexCoord'); r = n.new('ShaderNodeMix'); r.data_type = 'RGBA'; r.blend_type = 'MIX'
    z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = .55; z.inputs['Detail'].default_value = 2
    a = lin(coul); r.inputs[6].default_value = tuple(x * .95 for x in a[:3]) + (1,); r.inputs[7].default_value = tuple(min(1, x * 1.05) for x in a[:3]) + (1,)
    f = n.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 42; f.inputs['Detail'].default_value = 8; f.inputs['Roughness'].default_value = .62
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = grain; u.inputs['Distance'].default_value = .012
    L.new(c.outputs['Object'], z.inputs['Vector']); L.new(z.outputs[0], r.inputs[0]); L.new(r.outputs[2], b.inputs['Base Color'])
    L.new(c.outputs['Object'], f.inputs['Vector']); L.new(f.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=taille); o = bpy.context.object; o.data.materials.append(m); return o

def nappe(nom, f, w, h, nx, ny, mat, uv=(0, 1), ep=0):
    """Une feuille : la hauteur z = f(x, y) sur une grille ; uv = bande horizontale de l'image à poser."""
    V, F, U = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = w * i / nx, h * j / ny; p = f(x, y); V.append(p if len(p) == 3 else (x, y, p[0]))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; F.append((a, a + 1, a + nx + 2, a + nx + 1)); U += [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
    me = bpy.data.meshes.new(nom); me.from_pydata(V, [], F); l = me.uv_layers.new()
    for k, (i, j) in enumerate(U): l.data[k].uv = (uv[0] + (uv[1] - uv[0]) * i / nx, j / ny)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(nom, me); bpy.context.collection.objects.link(o); me.materials.append(mat)
    if ep: s = o.modifiers.new('ep', 'SOLIDIFY'); s.thickness = ep; s.offset = -1
    return o

def pose(objs, x=0, y=0, z=0, rot=0, cx=0, cy=0, incl=(0, 0)):
    """Regroupe les feuilles d'un support et les pose sur la table (rot en degrés autour du centre cx, cy)."""
    e = bpy.data.objects.new('support', None); bpy.context.collection.objects.link(e)
    for o in objs: o.parent = e; o.location = (o.location.x - cx, o.location.y - cy, o.location.z)
    e.location = (x, y, z); e.rotation_euler = (math.radians(incl[0]), math.radians(incl[1]), math.radians(rot)); return e

def ferme(couv, w=1.48, h=2.10, ep=.028, leve=.035, feuilles=10, dos=None, tranche='#F4F1EA'):
    """Brochure piquée fermée : dos arrondi à gauche, couverture qui se soulève un peu au bord libre, feuilles visibles sur la tranche."""
    r = ep * .5; O = []
    def prof(z0, z1, lv):
        def f(x, y):
            a = min(1, x / (r * 2.2)); b = math.sqrt(max(0, 1 - (1 - a) ** 2)); u = x / w
            return (z0 + (z1 - z0) * b + lv * u ** 2.4 * (1 + .25 * math.sin(y * 1.3 + .6)),)
        return f
    pb = papier(coul=tranche, grain=0)
    for k in range(feuilles):
        q = (k + 1) / (feuilles + 1)
        O.append(nappe('f%d' % k, prof(ep * .5, ep * q, leve * q), w - .004 - .003 * abs(q - .5), h - .002, 40, 6, pb))
    O.append(nappe('dos', prof(ep * .5, .001, 0), w, h, 40, 6, papier(dos) if dos else pb))
    O.append(nappe('couv', prof(ep * .5, ep, leve), w, h, 90, 40, papier(couv), ep=.0022)); return O

def ouverte(g, d, w=1.48, h=2.10, ep=.05, feuilles=7, creux=.075, bord=.02, tranche='#F6F3EC', leve_d=0, leve_g=0):
    """Brochure ouverte à plat : les deux pages plongent dans le pli puis retombent, les feuilles du dessous se devinent sur les bords."""
    O = []; pb = papier(coul=tranche, grain=0)
    def prof(k, lv):
        q = 1 - k * .9 / max(1, feuilles)
        def z(x, y):
            u = x / w; return ep * q * (1 - math.exp(-x / creux)) * (1 - .62 * u ** 1.6) + lv * u ** 3 * (.8 + .2 * math.cos(y * 1.1)) + .0015
        return z
    for cote, img, lv in ((1, d, leve_d), (-1, g, leve_g)):
        for k in range(feuilles, -1, -1):
            z = prof(k, lv * (1 - k / (feuilles + 1))); ww = w + (.0035 * k if k else 0) - .004
            f = (lambda z: (lambda x, y: (cote * x, y, z(x, y))))(z)
            o = nappe('p%d' % k, f, ww, h - (.002 if k else 0), 120 if not k else 50, 30 if not k else 4, papier(img, rug=.46, grain=.03) if not k else pb, uv=(0, 1) if cote > 0 else (1, 0))
            if cote < 0:
                for p in o.data.polygons: p.flip()
            O.append(o)
    return O

def feuille(img, w, h, z=.004, vague=.006, graine=1, ep=.0016):
    """Une feuille seule (affiche, dépliant ouvert) : posée à plat, à peine ondulée."""
    random.seed(graine); a, b = random.uniform(.6, 1.3), random.uniform(.6, 1.3); p, q = random.uniform(0, 6), random.uniform(0, 6)
    return [nappe('feuille', lambda x, y: (z + vague * (1 + math.sin(x * a * 2 + p) * math.sin(y * b * 2 + q)) / 2 + vague * 1.4 * (abs(x / w - .5) * 2) ** 6,), w, h, 60, 60, papier(img), ep=ep)]

def aire(pos, vers, tx, ty, w, coul=(1, 1, 1)):
    l = bpy.data.lights.new('aire', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = tx, ty, w, coul
    o = bpy.data.objects.new('aire', l); bpy.context.collection.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(vers) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o

def lumiere(force=1.0, chaud=(1, .965, .92), ciel=.42, angle=(-6.5, 5.0, 6.2), taille=2.6):
    """La lumière du studio : une fenêtre haute à gauche, un rappel doux en face, un ciel neutre. La même pour tous les projets."""
    aire(angle, (0, 0, 0), taille, taille * 1.25, 760 * force, chaud); aire((7, -3.5, 5.5), (0, 0, 0), 6, 6, 105 * force, (.93, .96, 1))
    w = bpy.data.worlds.new('ciel'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.95, .97, 1, 1); b.inputs[1].default_value = ciel * force

def camera(pos, vers, focale=70, f=None, net=None):
    c = bpy.data.cameras.new('cam'); c.lens = focale; o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(vers) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(net or vers) - Vector(pos)).length
    return o

def rend(fichier):
    bpy.context.scene.render.filepath = os.path.abspath(fichier); bpy.ops.render.render(write_still=True)

def recto_verso(r, v):
    """Une feuille imprimée des deux côtés : l'image change selon la face que l'on voit (le verso est en miroir)."""
    m, t, n, b = _mat('rv'); L = t.links; b.inputs['Roughness'].default_value = .48; b.inputs['Specular IOR Level'].default_value = .3
    im = []
    for f in (r, v):
        i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.abspath(f), check_existing=True); i.interpolation = 'Cubic'; i.extension = 'EXTEND'; im.append(i)
    c = n.new('ShaderNodeUVMap'); s = n.new('ShaderNodeMapping'); s.inputs['Scale'].default_value = (-1, 1, 1); s.inputs['Location'].default_value = (1, 0, 0)
    L.new(c.outputs[0], im[0].inputs[0]); L.new(c.outputs[0], s.inputs[0]); L.new(s.outputs[0], im[1].inputs[0])
    g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'
    L.new(g.outputs['Backfacing'], x.inputs[0]); L.new(im[0].outputs[0], x.inputs[6]); L.new(im[1].outputs[0], x.inputs[7]); L.new(x.outputs[2], b.inputs['Base Color']); return m

def tourne(recto, verso, t, w=1.48, h=2.10, ep=.05, creux=.075, leve_d=0, leve_g=0):
    """La page qui tourne : t de 0 (à droite) à 1 (à gauche). Le bord libre part le premier, le pied suit, et la feuille se cintre."""
    N, M = 90, 24; e = lambda x: (lambda a: a * a * (3 - 2 * a))(max(0, min(1, x)))
    plat = lambda x: ep * (1 - math.exp(-abs(x) / creux)) * (1 - .62 * (abs(x) / w) ** 1.6) + .0045
    pts = []
    for j in range(M + 1):
        y = h * j / M; ty = t + .07 * (.5 - j / M) * math.sin(math.pi * t); a, b = math.pi * e((ty - .16) / .84), math.pi * e(ty / .86); X = Z = 0; L = []
        for i in range(N + 1):
            u = i / N; k = 1 - math.sin(math.pi * max(0, min(1, ty)))
            sol = plat(X) + (leve_d if X > 0 else leve_g) * min(1, abs(X) / w) ** 3 * (.8 + .2 * math.cos(y * 1.1)) + .003 * min(1, abs(X) / .05)  # jamais sous la page posée
            L.append((X, y, max(sol, Z + plat(X) * k + .0045 * (1 - k))))
            f = a + (b - a) * u ** .8; X += math.cos(f) * w / N; Z += math.sin(f) * w / N
        pts.append(L)
    V = [p for L in pts for p in L]; F = []; U = []
    for j in range(M):
        for i in range(N): q = j * (N + 1) + i; F.append((q, q + 1, q + N + 2, q + N + 1)); U += [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
    me = bpy.data.meshes.new('page'); me.from_pydata(V, [], F); l = me.uv_layers.new()
    for k, (i, j) in enumerate(U): l.data[k].uv = (i / N, j / M)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('page', me); bpy.context.collection.objects.link(o); me.materials.append(recto_verso(recto, verso)); return [o]
