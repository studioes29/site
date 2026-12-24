"""le cahier de prêt, photographié sur le banc du local : page gondolée, gouttes, lumière rasante"""
import bpy,numpy as np,math,sys,random
q,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def lin(h): return tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def mat(n,c,ro=.6,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=ro
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def obj(n,V,F,m,uv=None):
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(m)
    if uv is not None: l=me.uv_layers.new();l.data.foreach_set('uv',np.float32([uv[v.vertex_index] for v in me.loops]).ravel())
    for p in me.polygons:p.use_smooth=True
    return o
H=np.load('h.npy');ny,nx=H.shape;W,D=17.,22.
def feuille(z,h,m,uv=True,dx=0,dy=0,bombe=.0):
    X,Y=np.meshgrid(np.linspace(-W/2,W/2,nx),np.linspace(D/2,-D/2,ny));Z=z+h+bombe*np.exp(-(X+W/2)/2.2)
    V=np.stack([X+dx,Y+dy,Z],-1).reshape(-1,3).tolist();F=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ny-1) for i in range(nx-1)]
    U=np.stack([X/W+.5,Y/D+.5],-1).reshape(-1,2);return obj('f',V,F,m,U)
pa=mat('page',(1,1,1),.62,Specular_IOR_Level=.3);t=pa.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load('/home/claude/w/hw/c/page.png');i.interpolation='Cubic';i.extension='EXTEND';t.links.new(i.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color'])
nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=8;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],nz.inputs['Vector']);t.links.new(nz.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal'])
bl=mat('bl',lin('#F3F0E6'),.7)
par=bpy.data.objects.new('p',None);sc.collection.objects.link(par)
def boite(x0,x1,y0,y1,z0,z1,m):
    V=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];o=obj('b',V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);[setattr(p,'use_smooth',False) for p in o.data.polygons];md=o.modifiers.new('b','BEVEL');md.width=.03;md.segments=2;return o
O=[boite(-W/2-.25,W/2+.18,-D/2-.18,D/2+.18,0,.07,mat('couv',lin('#1E4F86'),.45))]
rd=random.Random(2)
for k in range(9): O.append(feuille(.09+.045*k,H*.02*k,bl,dx=rd.uniform(-.05,.05),dy=rd.uniform(-.05,.05)))
O.append(feuille(.52,H*.17,pa))
# gouttes : petites calottes d'eau posées sur la page
eau=mat('eau',(1,1,1),.0,Transmission_Weight=1.,IOR=1.33)
def goutte(px,py,r):
    x,y=(px/1870-.5)*W,(.5-py/2420)*D;j,i=min(ny-1,int(py/2420*ny)),min(nx-1,int(px/1870*nx));z=.52+H[j,i]*.17
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r,location=(x,y,z-.02*r));o=bpy.context.object;o.scale=(rd.uniform(.9,1.2),rd.uniform(.9,1.15),.50);o.data.materials.append(eau);[setattr(p,'use_smooth',True) for p in o.data.polygons];O.append(o)
for o in O: o.parent=par
par.rotation_euler=(0,0,math.radians(-5))
# banc : planches peintes
bois=mat('bois',lin('#2C6E78'),.5);t=bois.node_tree;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.10,7.5,1);n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.6;n1.inputs['Detail'].default_value=9;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.05
t.links.new(tc.outputs['Object'],mp.inputs['Vector']);t.links.new(mp.outputs[0],n1.inputs['Vector']);t.links.new(n1.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.34;cr.color_ramp.elements[0].color=(*lin('#28646E'),1);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=(*lin('#2F737D'),1);t.links.new(n1.outputs['Fac'],cr.inputs['Fac']);t.links.new(cr.outputs[0],b.inputs['Base Color'])
for k in range(-4,5): p=boite(-40,40,-4.4,4.4,-1.6,0,bois);p.location=(k*3.1,k*9.05+2.2,0);p.modifiers['b'].width=.12
def lampe(loc,vers,sx,sy,w,c):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=w;l.color=c;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc
    from mathutils import Vector;o.rotation_euler=(Vector(vers)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
lampe((-52,34,30),(0,0,0),16,22,70000,(1,.93,.84));lampe((40,-30,60),(0,0,0),60,60,16000,(.80,.90,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.88,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.10
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
from mathutils import Vector
v=Vector((.55,2.1,.5));co.location=v+Vector((1.5,-24,58));co.rotation_euler=(v-co.location).to_track_quat('-Z','Y').to_euler();cam.lens=122;cam.sensor_width=36;cam.dof.use_dof=True;cam.dof.focus_distance=(v-co.location).length;cam.dof.aperture_fstop=.9;cam.sensor_fit='HORIZONTAL'
r=sc.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=1260//q,1575//q;sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=10
sc.view_settings.view_transform='Raw';r.image_settings.file_format='OPEN_EXR';r.image_settings.color_depth='32';r.filepath='/home/claude/w/hw/c/'+out+'.exr';bpy.ops.render.render(write_still=True)
im=bpy.data.images.load('/home/claude/w/hw/c/'+out+'.exr');a=np.zeros(im.size[0]*im.size[1]*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(im.size[1],im.size[0],4)[::-1,:,2::-1];np.save(out+'.npy',a)
