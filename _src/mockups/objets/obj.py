"""objets de papier détourés, vus de dessus : python3 obj.py <objet> <réduction> <tirages> <sortie>"""
import bpy,sys,os,math,numpy as np
from mathutils import Vector as V
n_,Q,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
lin=lambda h:tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def im(p,raw=False):
    i=bpy.data.images.load(os.path.abspath(p),check_existing=True)
    if raw:i.colorspace_settings.name='Non-Color'
    return i
def mat(n,img=None,col=(.9,.88,.84),ro=.6,coat=0.,cro=.15,grain=.25,ech=9.,spec=.3,dark=1.):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=cro;b.inputs['Specular IOR Level'].default_value=spec;b.inputs['Base Color'].default_value=(*col,1)
    if img: i=t.nodes.new('ShaderNodeTexImage');i.image=im(img);i.interpolation='Cubic';i.extension='EXTEND';t.links.new(i.outputs[0],b.inputs['Base Color'])
    if grain:
        c=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/ech,)*3;g=t.nodes.new('ShaderNodeTexImage');g.image=im('t/pap.png',True);g.extension='REPEAT';bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=grain;bp.inputs['Distance'].default_value=.03
        t.links.new(c.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def feuille(n,w,h,f,ms,ep=.03,r=0.,nx=90,ny=120,dx=0,dy=0):
    """feuille w x h, hauteur f(u,v) avec u,v de 0 à 1 (u depuis la gauche, v depuis le bas) ; ms : face, tranche ; r : coins ronds"""
    U=np.linspace(0,1,nx+1);Vv=np.linspace(0,1,ny+1);P=[];uv=[]
    for v in Vv:
        yy=(v-.5)*h;d=max(0,abs(yy)-(h/2-r));q=(w/2-r+math.sqrt(max(0,r*r-d*d)))/(w/2) if r else 1
        for u in U: x=(u-.5)*w*q;uu=x/w+.5;P.append((x+dx,yy+dy,f(uu,v)));uv.append((uu,v))
    N=(nx+1)*(ny+1);F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new(n);me.from_pydata(P,[],F);l=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for k in p.loop_indices: l.data[k].uv=uv[me.loops[k].vertex_index]
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    for m in ms: me.materials.append(m)
    s=o.modifiers.new('e','SOLIDIFY');s.thickness=ep;s.offset=-1;s.material_offset=len(ms)-1;s.material_offset_rim=len(ms)-1
    k=o.modifiers.new('b','BEVEL');k.width=min(ep*.3,.012);k.segments=2;k.limit_method='ANGLE';k.angle_limit=math.radians(60);return o
pap=mat('pap',col=lin('#F4EFE6'),ro=.8,grain=.15)
if n_.startswith('tir_'):
    w,h=24,24*1734/1322
    f=lambda u,v:.05+.55*(abs(u-.5)*2)**3.2*(.35+.65*v)+.35*max(0,(u+(1-v)-1.45))**1.5
    feuille('t',w,h,f,[mat('f',f't/{n_}.png',ro=.42,coat=.55,cro=.22,grain=.05),pap],.045)
if n_ in('avant','arriere'):   # carte de visite : une fenêtre de 36 x 54 mm la traverse
    w,h=5.4,8.5;ep=.12;from shapely.geometry import box;X=lambda g:g.buffer(-.21).buffer(.42).buffer(-.21)
    fen=X(box(.32,.32,5.08,8.18).difference(box(-1,-1,3.5,2.42)).difference(box(3.78,6.52,9,9)));sg=1 if n_=='avant' else -1;fen=[((x-2.7)*sg,y-4.25) for x,y in list(fen.exterior.coords)[:-1]]
    def rr(cx,cy,a,b,r,k=14):
        P=[]
        for x,y,q in((cx+a/2-r,cy+b/2-r,0),(cx-a/2+r,cy+b/2-r,90),(cx-a/2+r,cy-b/2+r,180),(cx+a/2-r,cy-b/2+r,270)):
            for i in range(k+1): t=math.radians(q+90*i/k);P.append((x+r*math.cos(t),y+r*math.sin(t)))
        return P
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=ep/2;cu.bevel_depth=.006;cu.bevel_resolution=2;cu.offset=-.006
    for P in(rr(0,0,w,h,.38,24),fen):
        sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
        for q,(x,y) in zip(sp.points,P): q.co=(x,y,0,1)
    o=bpy.data.objects.new('c',cu);sc.collection.objects.link(o);o.location=(0,0,ep/2+.02)
    m=mat('f',col=lin('#E9E0D0'),ro=.66,grain=.5,ech=5.);t=m.node_tree;b=t.nodes['Principled BSDF'];c=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/w,1/h,1);mp.inputs['Location'].default_value=(.5,.5,0);i=t.nodes.new('ShaderNodeTexImage');i.image=im(f't/{n_}.png');i.interpolation='Cubic';i.extension='EXTEND'
    g=t.nodes.new('ShaderNodeNewGeometry');z=t.nodes.new('ShaderNodeSeparateXYZ');k=t.nodes.new('ShaderNodeMath');k.operation='GREATER_THAN';k.inputs[1].default_value=.8;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*lin('#E9E0D0'),1)
    for a_,b_ in((c.outputs['Object'],mp.inputs[0]),(mp.outputs[0],i.inputs[0]),(g.outputs['True Normal'],z.inputs[0]),(z.outputs[2],k.inputs[0]),(k.outputs[0],x.inputs[0]),(i.outputs[0],x.inputs[7]),(x.outputs[2],b.inputs['Base Color'])): t.links.new(a_,b_)
    cu.materials.append(m)
if n_ in('carte','dos'):
    w,h=5.4,8.5;feuille('c',w,h,lambda u,v:.06+.05*(abs(u-.5)*2)**2.5,[mat('f',f't/{n_}.png',ro=.62,grain=.55,ech=5.),mat('n',col=lin('#A08BE6'),ro=.7,grain=0)],.07,r=.24)
if n_=='devis':
    w,h=21,29.7
    def f(u,v):
        z=0
        for c in(1/3,2/3): z+=.42*math.exp(-abs(v-c)*16)*(1 if c<.5 else -.7)
        return .5+z*.8+.35*(abs(u-.5)*2)**4+.25*v*v
    feuille('d',w,h,f,[mat('f','t/devis.png',ro=.75,grain=.3)],.02,ny=240)
if n_=='brochure':
    w,h=21,29.7;E=.62;r=.55
    def bloc(k):   # k : 0 dessous, 1 couverture
        def f(u,v):
            x=u*w;a=math.sqrt(max(0,1-((r-x)/r)**2)) if x<r else 1
            return .04+E*k*a+ (.10+.75*k*k)*max(0,u-.25)**2.2*(.75+.5*(1-v))*k
        return f
    a=lambda i:f'/home/claude/w/pr/sou/a{i:02d}.jpg';N=7
    feuille('dos',w,h,bloc(0),[mat('f',a(32),ro=.5)],.04)
    for i in range(1,N): k=i/N;feuille(f'p{i}',w-.10+.012*(i%3),h-.06,bloc(k*.93),[mat(f'p{i}',a(31-2*i),ro=.7,grain=0),pap],.025,dx=.02*math.sin(i*2.1))
    feuille('couv',w,h,bloc(1),[mat('c',a(1),ro=.40,coat=.35,cro=.28,grain=.10),pap],.045)
# table invisible à l'image, qui renvoie la lumière
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.02));tb=bpy.context.object;tb.data.materials.append(mat('table',col=lin('#E6DCCB'),ro=.9,grain=0));tb.visible_camera=False
M=max(w,h)
def aire(loc,s,e,col):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=s;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler()
k=M/30
aire((-60*k,55*k,62*k),(38*k,38*k),21000*k*k*float(os.environ.get('LUM',1)),(1,.965,.92));aire((70*k,-30*k,80*k),(70*k,70*k),2600*k*k,(.93,.95,1))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(1,.98,.95,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.42
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;d=200*k;el=math.radians(84);co.location=(0,-d*math.cos(el),d*math.sin(el));co.rotation_euler=(-V(co.location)).to_track_quat('-Z','Y').to_euler()
W_,H_=w*1.09,h*1.075;cam.sensor_width=36;cam.sensor_fit='HORIZONTAL';cam.lens=36*d/W_;L={'brochure':1300,'devis':1200,'dos':700,'avant':760,'arriere':760}.get(n_,1300)
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=SPP;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=5
sc.render.film_transparent=True;sc.render.resolution_x=L//Q;sc.render.resolution_y=round(L*H_/W_)//Q;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=os.path.abspath(OUT+'.exr');bpy.ops.render.render(write_still=True)
r=bpy.data.images.load(sc.render.filepath);a=np.empty(r.size[0]*r.size[1]*4,np.float32);r.pixels.foreach_get(a);np.save(OUT+'.npy',a.reshape(r.size[1],r.size[0],4)[::-1].astype(np.float16))
