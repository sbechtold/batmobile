import sys,bpy,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
P=Path(sys.argv[-1]).resolve()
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
r=np.hypot(x-66.88,z-15.125)
# Bury the previous wing inside the swept replacement above the wheel lip.
a=ease((x-40)/15)*ease((s-22)/5)*ease((z-18)/7)*ease((r-18.8)/4)
base=np.interp(x,[35,45,55,66,76,85,95,105,120],[32,32,35,35,34,30,23,19,19])
v[:,2]-=a*np.maximum(0,z-base)
v[:,1]+=a*(np.sign(y)*(34+.53*(s-34))-y)
v[:,0]-=a*np.maximum(0,x-99)
# Roll the outer corners around each lamp while preserving the lamp seats.
roll=ease((x-82)/15)*ease((s-40)/6)
v[:,1]-=np.sign(y)*roll*(2.7*ease((11-z)/7)+1.4*ease((z-13)/9))
v[:,0]-=roll*ease((x-98)/6)*1.6
# Ease donor sidewall inside the new quarter.
w=ease((x-50)/12)*ease((s-30)/8)*ease((r-18.7)/2.1)
v[:,1]-=np.sign(y)*w*(2.5+2*ease((12-z)/8))
v[:,0]-=w*ease((x-98)/6)*1.7
v[:,2]-=w*ease((z-25)/8)*1.25
# Recess the high outer edge of the old arch behind the rounded surface.
cover=ease((x-43)/14)*ease((91-x)/12)*ease((s-38)/7)*ease((z-22)/11)
v[:,1]-=np.sign(y)*cover*6.2
put(body,v)
data=np.load(P/'wing.npz')
for side in [-1,1]:
 mesh=bpy.data.meshes.new('V49 quarter '+str(side))
 points=data['v']*[1,side,1]
 faces=data['f'][:,::side]
 mesh.from_pydata(points.tolist(),[],faces.tolist())
 mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
 mesh.materials.append(body.data.materials[0])
 mesh.update()
 wing=bpy.data.objects.new(mesh.name,mesh)
 bpy.context.collection.objects.link(wing)
print('quarter bounds',points.min(0),points.max(0),flush=True)
for n,old in before.items():
 changed=np.any(coords(bpy.data.objects[n])!=old,axis=1)
 if changed.any():
  assert n==body.name and old[changed,0].min()>35
  print(n,changed.sum(),flush=True)
render('stern',(300,0,28),(77,0,28),118,(1400,780))
render('quarter',(244,-159,111),(74,0,25),151,(1400,850))
render('profile',(67,-300,28),(67,0,28),127,(1400,690))
render('rear',(211,-207,114),(25,0,22),212,(1400,800))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V49-study.blend'),compress=True)
