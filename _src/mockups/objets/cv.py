import sys,os
exec(open('bul.py').read().split("R=489/313")[0])
import cv2
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import affinity
var=sys.argv[1];LAR=int(os.environ.get('LAR',800));RT=54/85 if sys.argv[1]>'D' else 85/54
sc.render.resolution_x=LAR;sc.render.resolution_y=round(LAR/RT)
H_=1750;W_=round(H_*RT);
pts="179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92".split();P=Polygon([(float(pts[i])-150,float(pts[i+1])-150) for i in range(0,len(pts),2)]).buffer(0)
CA=box(-W_/2,-H_/2,W_/2,H_/2)
def lignes(g,pas,ep,n0,n1,signe):
    """filets concentriques : anneaux de largeur ep tous les pas"""
    L=[]
    for k in range(n0,n1):
        a=g.buffer(signe*k*pas,join_style=2,mitre_limit=20);b=g.buffer(signe*(k*pas+ep),join_style=2,mitre_limit=20)
        if a.is_empty:break
        L.append((k,(b.difference(a) if signe>0 else a.difference(b)).intersection(CA)))
    return L
def T(g,s,dx=0,dy=0,r=0): return affinity.translate(affinity.scale(affinity.rotate(g,r,origin=(0,0)),s,s,origin=(0,0)),dx,dy)
if var=='A':     # le cadre du logo se répète jusqu'aux bords
    s=4.6;S=lignes(T(P,s),17,14,0,20,-1);F=box(-46.3*s,-90*s,46.3*s,90*s);S+=lignes(F,30,13,0,60,1)
if var=='B':     # le monogramme, immense, coupé par les bords
    s=17.5;S=lignes(T(P,s,-W_*.02,H_*.0,90),30,24,0,40,-1)
if var=='C':     # les filets naissent du monogramme lui-même
    s=5.0;S=lignes(T(P,s),18,15,0,20,-1);S+=lignes(T(P,s),34,11,1,60,1)
if var=='D':     # monogramme en hauteur, gravé en entier, calé à droite
    s=8.6;S=lignes(T(P,s,W_*.5-29.42*s-1.0*150,0),22,18.5,0,40,-1)
if var=='E':
    s=9.0;S=lignes(T(P,s),25,21,0,40,-1)
if var=='F':
    s=6.6;S=lignes(T(P,s),23,19,0,20,-1);F=box(-46.3*s,-90*s,46.3*s,90*s);S+=lignes(F,52,25,0,30,1)
if var=='G':
    s=7.2;S=lignes(T(P,s),35,29,0,20,-1);F=box(-44*s,-87*s,44*s,87*s);S+=lignes(F,43,35,0,40,1)
nx=np.zeros((H_,W_),np.float32);ny=nx.copy();fo=np.zeros((H_,W_),np.uint8)
TIL=float(os.environ.get('TIL',7))
for k,g in S:
    m=np.zeros((H_,W_),np.uint8);f=lambda c:np.round((np.array(c.coords)+[W_/2,H_/2])*16).astype(np.int32)
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type=='Polygon' and not q.is_empty: cv2.fillPoly(m,[f(q.exterior)]+[f(i) for i in q.interiors],255,cv2.LINE_AA,4)
    d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5);gx=cv2.Sobel(cv2.GaussianBlur(m.astype(np.float32),(0,0),5),cv2.CV_32F,1,0);gy=cv2.Sobel(cv2.GaussianBlur(m.astype(np.float32),(0,0),5),cv2.CV_32F,0,1);n_=np.sqrt(gx*gx+gy*gy)+1e-4
    a=np.radians(TIL+1.6*(k%3));on=m>0;nx[on]=(gx/n_*np.sin(a)*np.clip(n_/40,0,1))[on];ny[on]=(gy/n_*np.sin(a)*np.clip(n_/40,0,1))[on];fo=np.maximum(fo,m)
nx,ny=[cv2.GaussianBlur(q,(0,0),1.1) for q in(nx,ny)];nz=np.sqrt(1-nx*nx-ny*ny)
cv2.imwrite(f't/bn_cv{var}.png',((np.dstack([nx,-ny,nz])*.5+.5)[...,::-1]*65535).astype(np.uint16));cv2.imwrite(f't/bf_cv{var}.png',fo)
PH.default_value=float(os.environ.get('PHV',.2))
m=bpy.data.materials.new('dos');n=nodes(m);wv=tile(n,'t/ond.png',9.);gp=tile(n,'t/pap.png',5.)
nm=n.nodes.new('ShaderNodeNormalMap');nm.uv_map='UVMap';n.links.new(img(n,f't/bn_cv{var}.png',True,'UVMap').outputs[0],nm.inputs['Color'])
fb=bsdf(n,Base_Color=(.97,.95,.97,1),Metallic=1.,Roughness=.1);n.links.new(bump(n,wv.outputs[0],.3,.05,nm.outputs[0]),fb.inputs['Normal'])
ma=img(n,f't/bf_cv{var}.png',True,'UVMap');ca=bsdf(n,Base_Color=lin('171413'),Roughness=.66,Specular_IOR_Level=.2);n.links.new(bump(n,ma.outputs[0],.5,-.03,bump(n,gp.outputs[0],.5,.022)),ca.inputs['Normal'])
s=n.nodes.new('ShaderNodeMixShader');n.links.new(ma.outputs[0],s.inputs[0]);n.links.new(ca.outputs[0],s.inputs[1]);n.links.new(fb.outputs[0],s.inputs[2]);out(n,s.outputs[0])
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,.05));o=bpy.context.object;o.scale=(10.8*RT,10.8,1);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m)
sc.render.filepath=f'/home/claude/w/acc/o/cv_{var}.exr';bpy.ops.render.render(write_still=True)
r=bpy.data.images.load(sc.render.filepath);a=np.empty(r.size[0]*r.size[1]*4,np.float32);r.pixels.foreach_get(a);np.save(f'/home/claude/w/acc/o/cv_{var}.npy',a.reshape(r.size[1],r.size[0],4)[::-1].astype(np.float32))
