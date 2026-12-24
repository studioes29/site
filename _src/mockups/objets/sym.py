import sys,os
exec(open('bul.py').read().split("R=489/313")[0])
import gly,cv2
k,g,ech,nb=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);DY=float(os.environ.get('DY',.95));LAR=int(os.environ.get('LAR',972))
sc.render.resolution_x=LAR;sc.render.resolution_y=round(LAR/.64)
SZ=2400;ds=gly.field(gly.G[g],SZ,ech/100);P_=SZ*nb/1e4
big=cv2.GaussianBlur(ds,(0,0),1.2);gx=cv2.Sobel(big,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(big,cv2.CV_32F,0,1,ksize=5);nn=np.sqrt(gx*gx+gy*gy)+1e-6;ux,uy=gx/nn,gy/nn
i=np.floor(ds/P_);f=ds/P_-i;e=np.minimum(f,1-f)*P_
til=np.radians(float(os.environ.get('TIL',7))+1.6*(i%3)-4*(f-.5))
edge=np.clip(1-(e-2.)/5,0,1)*np.where(f<.5,-1,1)*np.radians(-14)
a=np.where(ds>0,til+edge,0);nx=(-ux*np.sin(a)).astype(np.float32);ny=(-uy*np.sin(a)).astype(np.float32);nx,ny=[cv2.GaussianBlur(q,(0,0),1.1) for q in(nx,ny)];nz=np.sqrt(1-nx*nx-ny*ny)
cv2.imwrite(f't/bn_{k}.png',((np.dstack([nx,-ny,nz])*.5+.5)[...,::-1]*65535).astype(np.uint16))
gr=max(4.,P_*.13);fo=((ds>0)&((f*P_>gr)|(i==0))).astype(np.uint8)*255;cv2.imwrite(f't/bf_{k}.png',cv2.GaussianBlur(fo,(0,0),.8))
PH.default_value=float(os.environ.get('PHV',.2))
m=bpy.data.materials.new('dos');n=nodes(m);wv=tile(n,'t/ond.png',9.);gp=tile(n,'t/pap.png',5.)
nm=n.nodes.new('ShaderNodeNormalMap');nm.uv_map='UVMap';n.links.new(img(n,f't/bn_{k}.png',True,'UVMap').outputs[0],nm.inputs['Color'])
fb=bsdf(n,Base_Color=(.97,.95,.97,1),Metallic=1.,Roughness=.1);n.links.new(bump(n,wv.outputs[0],.3,.05,nm.outputs[0]),fb.inputs['Normal'])
ma=img(n,f't/bf_{k}.png',True,'UVMap');ca=bsdf(n,Base_Color=lin(os.environ.get('NOIR','171413')),Roughness=.66,Specular_IOR_Level=.2);n.links.new(bump(n,ma.outputs[0],.5,-.03,bump(n,gp.outputs[0],.5,.022)),ca.inputs['Normal'])
s=n.nodes.new('ShaderNodeMixShader');n.links.new(ma.outputs[0],s.inputs[0]);n.links.new(ca.outputs[0],s.inputs[1]);n.links.new(fb.outputs[0],s.inputs[2]);out(n,s.outputs[0])
bpy.ops.mesh.primitive_plane_add(size=10.8,location=(0,DY,.05));o=bpy.context.object;o.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,.049));o2=bpy.context.object;mm=bpy.data.materials.new('c');n=nodes(mm);gp=tile(n,'t/pap.png',5.);ca=bsdf(n,Base_Color=lin(os.environ.get('NOIR','171413')),Roughness=.66,Specular_IOR_Level=.2);n.links.new(bump(n,gp.outputs[0],.5,.022),ca.inputs['Normal']);out(n,ca.outputs[0]);o2.data.materials.append(mm)
sc.render.filepath=f'/home/claude/w/acc/o/s_{k}.exr';bpy.ops.render.render(write_still=True)
r=bpy.data.images.load(sc.render.filepath);a=np.empty(r.size[0]*r.size[1]*4,np.float32);r.pixels.foreach_get(a);np.save(f'/home/claude/w/acc/o/s_{k}.npy',a.reshape(r.size[1],r.size[0],4)[::-1].astype(np.float32))
