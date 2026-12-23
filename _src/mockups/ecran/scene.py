import bpy,bmesh,math,sys,os,json
import numpy as np
sys.path.insert(0,'/home/claude/w/ecr');from touches import R as RG,L as LG
C=json.loads(sys.argv[1]);V=C.get('vue','cover');Q=C.get('q',4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;U=.01 # cm -> m ; on travaille en cm puis on réduit
U=1.0
def mat(n,base,ro=.5,me=0,coat=0,noise=None,bump=0,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*base,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=coat;b.inputs['Specular IOR Level'].default_value=spec
    if noise or bump:
        tc=t.nodes.new('ShaderNodeTexCoord');nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=noise or 40;nz.inputs['Detail'].default_value=6;t.links.new(tc.outputs['Object'],nz.inputs['Vector'])
        if bump: bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;t.links.new(nz.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def lin(h): return tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def bloc(n,w,d,h,r,e,m,loc=(0,0,0),parent=None,seg=10,dessous=False):
    """dalle aux coins arrondis (rayon r) et aux arêtes adoucies (e) ; posée sur z=0, centrée en x, y"""
    bm=bmesh.new();P=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for i in range(seg+1): a=math.radians(a0+90*i/seg);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    v=[bm.verts.new((x,y,0)) for x,y in P];f=bm.faces.new(v);x=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[k for k in x['geom'] if isinstance(k,bmesh.types.BMVert)],vec=(0,0,h))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if e>0:
        E=[k for k in bm.edges if abs(k.verts[0].co.z-k.verts[1].co.z)<1e-6 and (dessous or k.verts[0].co.z>h/2)];bmesh.ops.bevel(bm,geom=E,offset=e,segments=4,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);o.location=loc;me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    k=o.modifiers.new('n','WEIGHTED_NORMAL');k.keep_sharp=False;o.parent=parent;return o
def plan(n,w,h,m,loc,parent=None,rot=(0,0,0)):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))];o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;me.materials.append(m);o.parent=parent;return o
alu=mat('alu',lin(C.get('metal','#55535A')),.34,1,noise=900,bump=.06);noir=mat('noir',(.006,.006,.007),.42);touche=mat('touche',(.012,.012,.013),.48,noise=600,bump=.10);creux=mat('creux',(.02,.02,.022),.6);pave=mat('pave',lin(C.get('metal','#55535A')),.26,1)
W,D=31.6,22.2;port=bpy.data.objects.new('portable',None);sc.collection.objects.link(port)
B=bloc('socle',W,D,1.25,1.1,.16,alu,(0,0,.12),port,dessous=True);ZS=1.37
# clavier : un puits creusé dans le capot
KW,KD=27.6,10.9;KY=3.75
cut=bloc('cut',KW,KD,1,.35,0,creux,(0,KY,ZS-.16),port);md=B.modifiers.new('b','BOOLEAN');md.object=cut;md.operation='DIFFERENCE';md.solver='EXACT';cut.hide_render=True;B.modifiers.move(1,0)
u=(KW-.36)/14.5;rows=[.62,1,1,1,1,1];g=.17;y=KY+KD/2-.18
from PIL import Image,ImageDraw,ImageFont
AT=Image.new('L',(4096,4096),0);dr=ImageDraw.Draw(AT);ax=ay=0;LEG=[]
Fp='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
hk=(KD-.36-.62*u*.98)/5
for r,(ks,ls) in enumerate(zip(RG,LG)):
    h=(hk if r else .62*u*.98);x=-KW/2+.18;tot=sum(ls);un=(KW-.36)/tot
    for k,l in zip(ks,ls):
        w=l*un-g;cx,cy=x+l*un/2,y-h/2;fl=k in'◀▲▶' and k
        bloc('t',w,h-g,.17,.17,.045,touche,(cx,cy,ZS-.16),port,seg=4)
        if k: LEG.append((k,cx,cy,w,h-g))
        x+=l*un
    y-=h
# légendes : une seule feuille transparente au ras des touches
PX=130;im=Image.new('L',(int(KW*PX),int(KD*PX)),0);dr=ImageDraw.Draw(im)
for k,cx,cy,w,h in LEG:
    X,Y=(cx+KW/2)*PX,(KY+KD/2-cy)*PX
    if '|' in k:
        a,b=k.split('|');f=ImageFont.truetype(Fp,int(.40*PX));dr.text((X,Y-.27*PX),b,font=f,fill=255,anchor='mm');dr.text((X,Y+.27*PX),a,font=f,fill=255,anchor='mm')
    elif len(k)>1 and k[0]!='F': dr.text((X-w/2*PX+.16*PX,Y+h/2*PX-.16*PX),k,font=ImageFont.truetype(Fp,int(.29*PX)),fill=255,anchor='ls')
    else: dr.text((X,Y),k,font=ImageFont.truetype(Fp,int((.30 if len(k)>1 or k in'◀▲▶' else .52)*PX)),fill=255,anchor='mm')
im.save('_leg.png');ml=bpy.data.materials.new('leg');ml.use_nodes=True;t=ml.node_tree;t.nodes.clear();o_=t.nodes.new('ShaderNodeOutputMaterial');mx=t.nodes.new('ShaderNodeMixShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');pr=t.nodes.new('ShaderNodeBsdfPrincipled');pr.inputs['Base Color'].default_value=(.55,.55,.57,1);pr.inputs['Emission Color'].default_value=(1,.97,.95,1);pr.inputs['Emission Strength'].default_value=C.get('retro',.10);ti=t.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(os.path.abspath('_leg.png'));ti.image.colorspace_settings.name='Non-Color'
t.links.new(ti.outputs['Color'],mx.inputs['Fac']);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(pr.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o_.inputs[0]);plan('leg',KW,KD,ml,(0,KY,ZS+.0125),port)
# pavé tactile : fine rainure puis plaque
bloc('rain',12.62,7.62,.02,.52,0,noir,(0,-6.6,ZS-.0165),port);bloc('pave',12.42,7.42,.03,.46,.004,pave,(0,-6.6,ZS-.0225),port)
# encoche d'ouverture : entaille dans l'arête avant
c2=bloc('cut2',4.6,.9,1,.44,0,creux,(0,-D/2,ZS-.20),port);c2.hide_render=True;m2=B.modifiers.new('b2','BOOLEAN');m2.object=c2;m2.operation='DIFFERENCE';m2.solver='EXACT';B.modifiers.move(len(B.modifiers)-1,1)
# charnière et écran
ch=bpy.data.objects.new('charniere',None);sc.collection.objects.link(ch);ch.parent=port;ch.location=(0,D/2-.55,ZS+.02);ch.rotation_euler=(math.radians(C.get('ouv',108)),0,0)
bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=25.5,vertices=48,rotation=(0,math.pi/2,0),location=(0,D/2-.40,ZS-.12));cy=bpy.context.object;cy.parent=port;cy.data.materials.append(noir);[setattr(p,'use_smooth',True) for p in cy.data.polygons]
EH=21.3
# repère de l'écran : x droite, y vers le haut de l'écran, z vers l'arrière puis inversé
dos=bloc('dos',W,EH,.42,1.05,.12,alu,(0,EH/2+.12,-.42),ch,dessous=True);vit=bloc('vitre',W-.24,EH-.24,.05,.98,.02,noir,(0,EH/2+.12,-.015),ch)
verre=mat('verre',(.004,.004,.005),.09,coat=0);vit.data.materials[0]=verre
SW=W-1.1;SH=SW*10/16
me=me_ecran=bpy.data.materials.new('ecran');me.use_nodes=True;t=me.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.004,.004,.005,1);b.inputs['Roughness'].default_value=.10;i=i_ecran=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(C['ecran']));i.interpolation='Cubic';t.links.new(i.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=C.get('lum',1.0)
plan('ecran',SW,SH,me,(0,EH/2+.12+.12,.0375),ch)
bpy.ops.mesh.primitive_cylinder_add(radius=.11,depth=.004,vertices=32,location=(0,EH+.12-.36,.0375));cm=bpy.context.object;cm.parent=ch;cm.data.materials.append(mat('cam',(.01,.012,.02),.05))
port.rotation_euler=(0,0,math.radians(C.get('rot',-14)));port.location=(*C.get('pos',(0,0)),0)
def dalle(n,w,h,r,z,m,parent,loc=(0,0),seg=16):
    """rectangle aux coins arrondis, plat, avec ses coordonnées d'image"""
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1): a=math.radians(a0+90*i/seg);P.append((cx+r*math.cos(a),cy+r*math.sin(a),0))
    me=bpy.data.meshes.new(n);me.from_pydata(P,[],[list(range(len(P)))]);uv=me.uv_layers.new()
    for k,(x,y,_) in enumerate(P): uv.data[k].uv=(x/w+.5,y/h+.5)
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);o.location=(loc[0],loc[1],z);o.parent=parent;me.materials.append(m);return o
def allume(img,lum,ro=.10):
    m=bpy.data.materials.new('al');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.004,.004,.005,1);b.inputs['Roughness'].default_value=ro;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(img),check_existing=True);i.interpolation='Cubic';i.extension='EXTEND';t.links.new(i.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=lum;return m
def papier(img):
    m=bpy.data.materials.new('pa');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.35;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(img),check_existing=True);i.interpolation='Cubic';i.extension='EXTEND';t.links.new(i.outputs['Color'],b.inputs['Base Color']);return m
def vide(n,loc,rot=(0,0,0),parent=None): o=bpy.data.objects.new(n,None);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=parent;return o
def ote_portable():
    for o in list(bpy.data.objects):
        if o.type=='MESH': o.hide_render=True;o.hide_viewport=True
if C.get('planche'):
    ote_portable()
    for k,(typ,img,x,y,w,h) in enumerate(C['planche']):
        p=vide('p%d'%k,(x+w/2,-(y+h/2),0))
        if typ=='papier':
            bloc('f',w,h,.045,.06,.008,papier(img),(0,0,.01),p);dalle('i',w-.01,h-.01,.055,.056,papier(img),p)
        else:   # écran seul : une vitre fine, bord noir, qui éclaire la table autour d'elle
            r=.55 if typ=='ecran' else 1.15;b_=.32 if typ=='ecran' else .30
            bloc('d',w,h,.55,r,.09,noir,(0,0,.03),p,seg=16,dessous=True);bloc('v',w-.10,h-.10,.05,r-.05,.02,verre,(0,0,.545),p,seg=16);dalle('e',w-2*b_,h-2*b_,r-b_*.8,.5975,allume(img,C.get('lum',1.0)),p)
if C.get('tel'):
    ote_portable();T=C['tel'];PW,PH,PT=7.16,14.98,.80
    pied=vide('pied',(*C.get('pos',(0,0)),0),(0,0,math.radians(C.get('rot',-14))))
    tit=mat('titane',lin(C.get('cadre','#77747A')),.30,1,noise=700,bump=.05);jnt=mat('joint',(.05,.05,.055),.5);vb=mat('vitre_tel',(.003,.003,.004),.045)
    ax=vide('axe',(0,0,T.get('z',.9)),(math.radians(T.get('incl',72)),0,0),pied)      # le téléphone se dresse, légèrement couché vers l'arrière
    c=vide('corps',(0,PH/2,0),(0,0,0),ax)
    bloc('cadre',PW,PH,PT,1.22,.20,tit,(0,0,-PT),c,seg=24,dessous=True)
    bloc('vitre',PW-.10,PH-.10,.10,1.17,.07,vb,(0,0,-.055),c,seg=24)
    EW,EHh=PW-.44,PH-.44;me_ecran=allume(T['img'],C.get('lum',1.0),.045);i_ecran=[n for n in me_ecran.node_tree.nodes if n.type=='TEX_IMAGE'][0];dalle('ecran_tel',EW,EHh,1.02,.0462,me_ecran,c,seg=24)
    if T.get('ile',1): dalle('ile',2.02,.58,.289,.0466,mat('ile',(.001,.001,.0015),.05),c,(0,EHh/2-.52),seg=20);T.get('ile',1) and dalle('obj',.20,.20,.099,.0469,mat('obj',(.004,.006,.02),.03),c,(.66,EHh/2-.52),seg=20)
    for sx,yy,hh in((-1,3.9,.55),(-1,2.35,1.05),(-1,.95,1.05),(1,1.9,1.65)):   # touches de côté
        o=bloc('bt',hh,.27,.10,.13,.03,tit,(sx*(PW/2-.025),yy,-PT/2),c,seg=10);o.rotation_euler=(math.pi/2,0,math.pi/2*sx) if 0 else (math.radians(90),0,math.radians(90)*sx)
    for sx in(-1,1):
        for yy in(PH/2-1.55,-PH/2+1.55): bloc('ant',.12,PT-.12,.012,.01,0,jnt,(sx*(PW/2-.0112),yy,-PT/2),c).rotation_euler=(math.radians(90),0,math.radians(90)*sx)
    if T.get('socle',1):   # support de bureau : un disque lourd, une tige, une plaque
        so=mat('socle',lin(T.get('socle_c','#2B2A2E')),.42,T.get('socle_me',1),noise=700,bump=.05)
        def cyl(r,h,loc,rot,m,par,b=.06):
            bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=loc,rotation=rot);o=bpy.context.object;o.parent=par;o.data.materials.append(m);[setattr(q,'use_smooth',True) for q in o.data.polygons];k=o.modifiers.new('b','BEVEL');k.width=b;k.segments=4;k.limit_method='ANGLE';n=o.modifiers.new('n','WEIGHTED_NORMAL');return o
        cyl(4.1,.75,(0,2.2,.375),(0,0,0),so,pied,.12);cyl(2.9,.55,(0,PH*.56-PH/2,-PT-.30),(0,0,0),so,c,.1);cyl(.42,9.0,(0,4.15,4.6),(math.radians(-6),0,0),so,pied,.05)
# plan de travail et mur
tb=mat('table',lin(C.get('table','#2A2230')),C.get('rt',.42),0,spec=.45)
t=tb.node_tree;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord')
mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.10,.16,.16);nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=11;nz.inputs['Roughness'].default_value=.62;nz.inputs['Distortion'].default_value=.35
t.links.new(tc.outputs['Object'],mp.inputs['Vector']);t.links.new(mp.outputs[0],nz.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');c0=lin(C.get('table','#2A2230'));cr.color_ramp.elements[0].position=.30;cr.color_ramp.elements[0].color=(*[v*.82 for v in c0],1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(*[v*1.12 for v in c0],1);t.links.new(nz.outputs['Fac'],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs['Base Color'])
mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=C.get('rt',.42)-.05;mr.inputs['To Max'].default_value=C.get('rt',.42)+.06;t.links.new(nz.outputs['Fac'],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Roughness'])
bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.05;bp.inputs['Distance'].default_value=.02;t.links.new(nz.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
TY=C.get('mur_y',46);o=bloc('table',300,TY+80,3,.5,.25,tb,(0,(TY-80)/2,-3))
mu=mat('mur',lin(C.get('mur','#3A2A3E')),.85,noise=1.6,bump=.25);plan('mur',500,300,mu,(0,TY+4,60),rot=(math.pi/2,0,0))
# lumières : l'écran d'abord, puis une fenêtre lointaine en fin de jour à gauche, très basse
def aire(n,loc,vers,sx,sy,w,col):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=w;l.color=col;o=bpy.data.objects.new(n,l);sc.collection.objects.link(o);o.location=loc
    from mathutils import Vector as Ve;o.rotation_euler=(Ve(vers)-Ve(loc)).to_track_quat('-Z','Y').to_euler();return o
for a in C.get('lampes',[]): aire(*a)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(*C.get('ciel',(.5,.55,.8)),1);wd.node_tree.nodes['Background'].inputs[1].default_value=C.get('amb',.02)
# prise de vue
F=C['cadres'][V];Wp,Hp=F['px'];cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;from mathutils import Vector as Ve
vz=Ve(F['vise']);az,el,di=[math.radians(F.get('az',0)),math.radians(F.get('el',14)),F['dist']];co.location=vz+Ve((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*di;co.rotation_euler=(vz-co.location).to_track_quat('-Z','Y').to_euler() if F.get('el',14)<89 else (0,0,0)
cam.sensor_width=36;cam.lens=F.get('mm',85);cam.sensor_fit='HORIZONTAL';cam.shift_x,cam.shift_y=F.get('dec',(0,0));cam.dof.use_dof=True;cam.dof.focus_distance=di+F.get('map',0);cam.dof.aperture_fstop=F.get('f',.05);cam.clip_end=5000;cam.clip_start=1
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=C.get('spp',96);cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.035;cy.max_bounces=6;cy.sample_clamp_indirect=6;cy.caustics_reflective=False
sc.render.resolution_x=Wp//Q;sc.render.resolution_y=Hp//Q;sc.render.resolution_percentage=100;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.filepath=os.path.abspath(C['sortie']+'.exr');
def tirer(nom):
    sc.render.filepath=os.path.abspath(nom+'.exr');bpy.ops.render.render(write_still=True)
    r=bpy.data.images.load(sc.render.filepath);a=np.empty(r.size[0]*r.size[1]*4,np.float32);r.pixels.foreach_get(a);np.save(nom+'.npy',a.reshape(r.size[1],r.size[0],4)[::-1,:,2::-1].astype(np.float16));bpy.data.images.remove(r)
if not C.get('passes'): tirer(C['sortie'])
else:
    # la lumière s'additionne : une passe pour la pièce, écran éteint, puis une passe par région de l'écran (12 régions qui se fondent l'une dans l'autre).
    # Chaque image d'un film n'a plus qu'à être pondérée : le clavier et la table reçoivent vraiment la couleur affichée.
    from bpy_extras.object_utils import world_to_camera_view as wv
    d=C['sortie'];os.makedirs(d,exist_ok=True);bpy.context.view_layer.update();e=bpy.data.objects['ecran_tel' if C.get('tel') else 'ecran'];px=lambda L:[[q.x*sc.render.resolution_x,(1-q.y)*sc.render.resolution_y] for q in (wv(sc,co,e.matrix_world@v) for v in L)];VV=[v.co.copy() for v in e.data.vertices]
    X_,Y_=max(v.x for v in VV),max(v.y for v in VV);json.dump(px([Ve((-X_,-Y_,0)),Ve((X_,-Y_,0)),Ve((X_,Y_,0)),Ve((-X_,Y_,0))]),open(d+'/coins.json','w'));json.dump(px(VV),open(d+'/contour.json','w'))
    t=me_ecran.node_tree;b=t.nodes['Principled BSDF'];L0=b.inputs['Emission Strength'].default_value
    b.inputs['Emission Strength'].default_value=0;tirer(d+'/piece')
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.hide_render=True
    wd.node_tree.nodes['Background'].inputs[1].default_value=0;pr.inputs['Emission Strength'].default_value=0;b.inputs['Emission Strength'].default_value=L0
    NX,NY=(3,4) if C.get('tel') else (4,3);json.dump([NX,NY],open(d+'/grille.json','w'));gx,gy=np.meshgrid((np.arange(128)+.5)/128*NX-.5,(np.arange(80)+.5)/80*NY-.5);gx=np.clip(gx,0,NX-1);gy=np.clip(gy,0,NY-1)
    for k in range(NX*NY):
        w_=np.clip(1-abs(gx-k%NX),0,1)*np.clip(1-abs(gy-k//NX),0,1);im_=bpy.data.images.new('z%d'%k,128,80,float_buffer=True,is_data=True);q_=np.ones((80,128,4),np.float32);q_[...,:3]=w_[::-1,:,None];im_.pixels.foreach_set(q_.ravel());im_.update();i_ecran.image=im_;i_ecran.interpolation='Linear';tirer(d+'/z%02d'%k)
