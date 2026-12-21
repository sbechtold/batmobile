import sys,bpy,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
P=Path(sys.argv[-1]).resolve()
objects=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith(('Circle','V43'))]
def sample():
 trees=[BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in objects]
 def height(x,y):
  return max([v.z for t in trees if (v:=t.ray_cast((x,y,65),(0,0,-1))[0]) is not None]+[0])
 return height
sc=bpy.context.scene
cam=sc.camera
from mathutils import Vector
def render(n,loc,tgt,scale,res):
 cam.location=loc
 cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(n+'.png'))
 bpy.ops.render.render(write_still=True)
def smooth(a,axis,sigma):
 n=int(4*sigma)
 w=np.exp(-.5*(np.arange(-n,n+1)/sigma)**2)
 return np.apply_along_axis(lambda b:np.convolve(np.pad(b,n,mode='edge'),w/w.sum(),mode='valid'),axis,a)
def ease(v):
 t=np.clip(v,0,1)
 return t**3*(10-15*t+6*t*t)
body=bpy.data.objects['Circle_Circle.002']
roof=bpy.data.objects['V43 windshield roof and scoop']
deck=bpy.data.objects['Circle.004_Circle.012']
def coords(o):
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 return v.reshape(-1,3)
def put(o,v):
 o.data.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
 o.data.update()
before={o.name:coords(o) for o in sc.objects if o.type=='MESH'}
v=coords(body)
x,y,z=v.copy().T
s=abs(y)
# Spread the crests, curving their outer tips back down.
dist=np.hypot(x-66.88,z-15.125)
base=np.interp(x,[40,55,68,78,86,95,104,110],[32,36,38,36,32,27,20,19])
fin=ease((x-45)/55)*ease((z-base+1)/12)*ease((s-24)/7)*ease((42-s)/3)*ease((dist-20)/4)
rise=ease((z-23)/30)
lateral=fin*(2.1+7.1*rise)
v[:,1]+=np.sign(y)*lateral
v[:,2]+=fin*(0.65-0.5*(s-35.4)-.065*(s-35.4)**2)
# Taper the four rib ends between the scallops.
tip=ease((x-95-.39*(z-24))/8)*fin
valleys=sum(np.exp(-((z-h)/1.58)**2) for h in [30.5,36.8,43.8])
v[:,0]-=tip*(2.9*valleys+.28*(s-37.4)**2)
# Roll over each rear shoulder while protecting wheel arch lip.
arch=ease((dist-18.8)/3)*ease((x-34)/23)*ease((104-x)/19)*ease((s-34)/10)*ease((z-19)/13)
v[:,2]-=arch*(.18+.64*ease((s-41)/6))
v[:,1]-=np.sign(y)*arch*.65
# Relax the surface between the rim of the wheel opening and the fin root.
m=body.data
e=np.empty(len(m.edges)*2,'i')
m.edges.foreach_get('vertices',e)
i,j=e.reshape(-1,2).T
i,j=np.r_[i,j],np.r_[j,i]
dist=np.hypot(x-66.88,z-15.125)
weight=ease((x-34)/14)*ease((103-x)/11)*ease((s-34)/7)*ease((z-17)/10)*ease((dist-18.8)/2.7)*ease((43-z)/6)
w=1/np.maximum(.18,np.linalg.norm(v[i]-v[j],axis=1))
den=np.maximum(1e-9,np.bincount(i,w,minlength=len(v)))
for _ in range(7):
 avg=np.array([np.bincount(i,w*q[j],minlength=len(v))/den for q in v.T]).T
 v+=.43*weight[:,None]*(avg-v)
# Preserve the inner edge, fair the outer return in radial coordinates.
radius=np.hypot(v[:,0]-66.88,v[:,2]-15.125)
wgt=ease((s-43)/2)*ease((z-18)/9)*ease((dist-18.8)/1.05)*ease((24-dist)/3)
for _ in range(10):
 avg=np.array([np.bincount(i,w*q[j],minlength=len(v))/den for q in v.T]).T
 v+=.32*wgt[:,None]*(avg-v)
r=np.hypot(v[:,0]-66.88,v[:,2]-15.125)
for k,offset in [(0,66.88),(2,15.125)]:
 v[:,k]+=(v[:,k]-offset)*(wgt>0)*np.maximum(0,radius-r)/np.maximum(r,.01)
# Ease the high squared corners above the lights.
corner=ease((dist-19)/3)*ease((x-82)/17)*ease((s-39)/7)*ease((z-19.5)/7)
v[:,1]-=np.sign(y)*corner*1.45
assert np.array_equal(v[dist<=18.8],before[body.name][dist<=18.8])
put(body,v)
bpy.context.view_layer.update()
# Form one continuous roof skin ahead of the vent bank.
objects=[roof,body,deck,bpy.data.objects['Circle.012_Circle.013']]
old=sample()
X=np.arange(34,68.751,.125)
Y=np.arange(-23,23.01,.125)
x,y=np.meshgrid(X,Y,indexing='ij')
h=np.array([[old(a,b) for b in Y[184:]] for a in X])
h=np.hstack([h[:,1:][:,::-1],h])
s=abs(y)
fair=smooth(smooth(h,0,29),1,13)
# Integral of a gradually increasing slope, tangent to the deck at 68 mm.
d=x-34
center=51.3-.468*(d-12.7*(1-np.exp(-d/12.7)))
fair+=(center-fair[:,184,None])*np.exp(-(s/12)**2)
fade=ease((x-34)/6)*ease((68.75-x)/5)*ease((23-s)/6)
edge=np.minimum.reduce([x-34,68.75-x,23-s])
z=h+(fair-h)*fade+.006-.015*ease(1-edge)
# Continue the vent panel slope forward across the donor seam.
extrap=h[-1]+(68.75-x)*.467
z+=(extrap-z)*ease((x-61)/5)*ease((15-s)/6)
for o in [body,roof,deck]:
 v=coords(o)
 a,b,c=v.T
 end=66.9 if o==deck else 68.25
 c-=2.0*ease((a-35)/4)*ease((end-a)/1.65)*ease((22-abs(b))/4)*ease((c-24)/5)
 put(o,v)
mesh=bpy.data.meshes.new('V48 intake through rear arch')
ids=np.arange(x.size).reshape(x.shape)[:-1,:-1].ravel()
faces=ids[:,None]+np.array([0,len(Y),len(Y)+1,1])
mesh.from_pydata(np.stack([x,y,z],axis=-1).reshape(-1,3).tolist(),[],faces.tolist())
mesh.materials.append(roof.data.materials[0])
mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
assert not mesh.validate()
mesh.update()
skin=bpy.data.objects.new(mesh.name,mesh)
bpy.context.collection.objects.link(skin)
objects.append(skin)
bpy.context.view_layer.update()
for n,v in before.items():
 diff=np.any(v!=coords(bpy.data.objects[n]),axis=1)
 if diff.any():
  print('CHANGED',n,diff.sum(),v[diff].min(0))
  assert n in [body.name,roof.name,deck.name] and v[diff,0].min()>=34 and v[diff,2].min()>=17
new=sample()
for f in [old,new]:
 a=np.array([f(q,0) for q in np.arange(34,90,.125)])
 print("worst",34+np.argmax(abs(np.diff(a,2)))*.125)
 print('SECTION',a[::32].round(2).tolist(),'peak slope step',np.max(abs(np.diff(a,2)))*8)
render('stern',(300,0,26),(77,0,26),118,(1400,730))
render('quarter',(244,-159,111),(74,0,25),151,(1400,850))
render('profile',(67,-300,26),(67,0,26),127,(1400,690))
render('rear',(211,-207,114),(25,0,22),212,(1400,800))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V48-study.blend'),compress=True)
