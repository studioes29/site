"""appareils détourés, même lumière que obj.py : python3 app.py <tel|ordi> <réduction> <tirages> <sortie> [el] [ouverture] [rot]"""
import sys,os,json,math
n_,Q,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4]);X=[float(v) for v in sys.argv[5:]]
EL,OUV,ROT=(X+[84,108,0][len(X):])
os.chdir('/home/claude/w/ecr')
Cf=dict(ecran=os.environ.get('EC','/home/claude/w/acc/t/gt.png'),ouv=OUV,rot=ROT,lum=float(os.environ.get('ECR',1.)),metal=os.environ.get('MET','#8E8B90'),cadre='#B9B4AE')
if n_=='tel': Cf['tel']=dict(img=os.environ.get('EC','/home/claude/w/app/e/pli_home.png'),ile=1,socle=0,incl=0,z=.9);Cf['rot']=0
sys.argv=['x',json.dumps(Cf)];src=open('scene.py',encoding='utf8').read().split('# plan de travail et mur')[0];_q=(Q,SPP,OUT,n_);exec(src);Q,SPP,OUT,n_=_q;os.chdir('/home/claude/w/acc')
from mathutils import Vector as V
w,h=(7.16,14.98) if n_=='tel' else (31.6,34.)
import numpy as np
def mat2(n,img=None,col=(.9,.88,.84),ro=.6,coat=0.,cro=.15,grain=.25,ech=9.,spec=.3,dark=1.):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=cro;b.inputs['Specular IOR Level'].default_value=spec;b.inputs['Base Color'].default_value=(*col,1)
    if img: i=t.nodes.new('ShaderNodeTexImage');i.image=im(img);i.interpolation='Cubic';i.extension='EXTEND';t.links.new(i.outputs[0],b.inputs['Base Color'])
    if grain:
        c=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/ech,)*3;g=t.nodes.new('ShaderNodeTexImage');g.image=im('t/pap.png',True);g.extension='REPEAT';bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=grain;bp.inputs['Distance'].default_value=.03
        t.links.new(c.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m


bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.02));tb=bpy.context.object;tb.data.materials.append(mat2('table',col=lin('#E6DCCB'),ro=.9,grain=0));tb.visible_camera=False
M=max(w,h)
for o in bpy.data.objects:
    if o.type=='MESH' and o.name.startswith('cut'): o.hide_render=True
def aire(loc,s,e,col):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=s;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler()
k=M/30
aire((-60*k,55*k,62*k),(38*k,38*k),21000*k*k*float(os.environ.get('LUM',1)),(1,.965,.92));(n_=='ordi') and aire((-70*k,20*k,18*k),(16*k,40*k),5200*k*k,(1,.97,.93));aire((70*k,-30*k,80*k),(70*k,70*k),2600*k*k,(.93,.95,1))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(1,.98,.95,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.42
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;d=(230 if n_=='ordi' else 200*k);el=math.radians(EL)
vz=V((0,PH/2 if n_=='tel' else 4,0 if n_=='tel' else 5));co.location=vz+V((0,-d*math.cos(el),d*math.sin(el)));co.rotation_euler=(vz-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.film_transparent=True;bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv
cam.sensor_width=36;cam.sensor_fit='HORIZONTAL';cam.lens=60;sc.render.resolution_x=sc.render.resolution_y=1000
P=[wv(sc,co,o.matrix_world@V(c)) for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and o.name!='Plane' for c in o.bound_box]
x0,x1,y0,y1=min(p.x for p in P),max(p.x for p in P),min(p.y for p in P),max(p.y for p in P);mg=.02*max(x1-x0,y1-y0);x0-=mg;x1+=mg;y0-=mg;y1+=mg
cam.lens=60/(x1-x0);cam.shift_x=((x0+x1)/2-.5)/(x1-x0);cam.shift_y=((y0+y1)/2-.5)/(x1-x0);L=int(os.environ.get('LG',640 if n_=='tel' else 1300));H_,W_=(y1-y0),(x1-x0)
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=SPP;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=5
sc.render.film_transparent=True;sc.render.resolution_x=L//Q;sc.render.resolution_y=round(L*H_/W_)//Q;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=os.path.abspath(OUT+'.exr');bpy.ops.render.render(write_still=True)
r=bpy.data.images.load(sc.render.filepath);a=np.empty(r.size[0]*r.size[1]*4,np.float32);r.pixels.foreach_get(a);np.save(OUT+'.npy',a.reshape(r.size[1],r.size[0],4)[::-1].astype(np.float16))
