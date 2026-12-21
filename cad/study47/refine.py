import sys,bpy,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
P=Path(sys.argv[-1]).resolve()
objects=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith(('Circle','V43','Continuous'))]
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
def ramp(t):
 u=np.clip(t,0,1)
 return u*u*(3-2*u)
def rect(x,y,a,b,r):
 u,v=abs(x)-a+r,abs(y)-b+r
 return np.minimum(np.maximum(u,v),0)+np.hypot(np.maximum(u,0),np.maximum(v,0))-r
def close(n):
 render(n,(-62,-115,84),(-35,-28,31.7),53,(1260,460))
close('before')
old=sample()
# Replace the visible skin across the separate donor hatches and cowl overlap.
x,y=np.meshgrid(np.linspace(-59,-10,491),np.linspace(20,35,151),indexing='ij')
def edge(a,b):
 return np.minimum.reduce([a+59,-10-a,b-20,35-b])
def recess(d,depth):
 return depth*ramp(.5-d/.22)
v=y-28.65
outline=rect(x+34.7,v,18.15,4.38,np.where(x<-35,4.36,.65))
cut=recess(abs(outline)-.29,.48)
for i in range(6):
 cut+=recess(rect(x+40-1.68*i,v,.405,2.65,.38),.62)
toe=rect(x+48.3,v,2.33,2.27,1.52)
cut+=recess(abs(toe)-.29,.42)*ramp((-46.65-x)/.4)
cut+=recess(rect(x+49,v,1.12,1.26,.42),.24)
patches=[]
for sign in [-1,1]:
 h=np.array([old(a,sign*b) for a,b in zip(x.flat,y.flat)]).reshape(x.shape)
 # Interpolate across untouched rails. Smooth the rails along the car.
 def rail(k):
  weights=np.exp(-.5*(np.arange(-30,31)/11)**2)
  return np.convolve(np.pad(h[:,k],30,mode='edge'),weights/weights.sum(),'valid')[:,None]
 t=(y-22.6)/11.6
 skin=(1-t)*rail(26)+t*rail(142)+.26*t*(1-t)
 blend=ramp((y-20.6)/3)*ramp((34.85-y)/1.32)*ramp((x+58)/4)*ramp((-10.5-x)/4.4)
 z=h+(skin-h)*blend-cut+.0-.018*ramp(1-edge(x,y))
 m=bpy.data.meshes.new('Flush gun door '+str(sign))
 ids=np.arange(x.size).reshape(x.shape)[:-1,:-1].ravel()
 faces=ids[:,None]+np.array([0,y.shape[1],y.shape[1]+1,1])
 m.from_pydata(np.stack([x,sign*y,z],axis=-1).reshape(-1,3).tolist(),[],faces[:,::sign].tolist())
 m.materials.append(bpy.data.objects['V43 windshield roof and scoop'].data.materials[0])
 m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
 assert not m.validate()
 m.update()
 p=bpy.data.objects.new(m.name,m)
 bpy.context.collection.objects.link(p)
 patches.append((p,z,skin))
for o in objects:
 m=o.data
 if o.name.startswith(("Circle.007","Circle.009","V43")):
  import bmesh
  bm=bmesh.new()
  bm.from_mesh(m)
  for _ in range(7):
   edges=[e for e in bm.edges if e.calc_length()>.48 and any(-62<v.co.x<-7 and 17<abs(v.co.y)<38 and v.co.z>26 for v in e.verts)]
   if not edges: break
   bmesh.ops.subdivide_edges(bm,edges=edges,cuts=1,use_grid_fill=True)
  bm.to_mesh(m)
  bm.free()
 data=np.empty(len(m.vertices)*3,'f')
 m.vertices.foreach_get('co',data)
 a,b,c=data.reshape(-1,3).T
 depth=2.65*ramp((edge(a,abs(b))-.75)/1.25)*ramp((c-25)/4)
 if depth.any():
  c-=depth
  m.vertices.foreach_set('co',data)
  m.update()
objects.extend(p for p,_,_ in patches)
bpy.context.view_layer.update()
new=sample()
for sign,(_,z,skin) in zip([-1,1],patches):
 mask=outline<.32
 err=np.array([new(a,sign*b)-d for a,b,d in zip(x[mask],y[mask],z[mask])])
 print('CHECK side',sign,'samples',len(err),'max protrusion mm',round(err.max(),5),'peak vs skin mm',round((z-skin)[mask].max(),5))
close('after')
render('high',(-192,-119,195),(-51,0,19),150,(1450,1030))
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render('front',(-250,-204,132),(-4,0,22),242,(1452,820))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V47-study.blend'),compress=True)
