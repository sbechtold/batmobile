import sys,bpy,numpy as np
from pathlib import Path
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
from mathutils.bvhtree import BVHTree
body=bpy.data.objects['Circle_Circle.002']
def survey(o):
 t=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
 for x in (30,40,50,60,67,70,80,90,100,110,116):
  z,y=max((p.z,i/10) for i in range(235,490) if (p:=t.ray_cast((x,i/10,65),(0,0,-1))[0]))
  print(x,round(z,2),y,[round(p.y,2) if (p:=t.ray_cast((x,60,h),(0,-1,0))[0]) else '-' for h in (25,28,30,32,33,34,35,36,37,38,40)])
def plan(n):
 cam.location=(69,0,300)
 cam.rotation_euler=(0,0,1.57079632679*-1)
 cam.data.ortho_scale=109
 sc.render.resolution_x,sc.render.resolution_y=1090,1080
 sc.render.filepath=str(P/(n+'.png'))
 bpy.ops.render.render(write_still=True)
survey(body)
plan('before')
def section(t,a):
 heights=np.array([p.z if (p:=t.ray_cast((a,b,64),(0,0,-1))[0]) else 0 for b in np.arange(24,48,.05)])
 k=np.flatnonzero(heights>heights.max()-.55)
 return 24+.025*(k[0]+k[-1]),heights.max()
stations=np.arange(36,118,.5)
def trace(obj):
 t=BVHTree.FromObject(obj,bpy.context.evaluated_depsgraph_get())
 return np.array([section(t,a) for a in stations]).T
prev=trace(body)[0]
def ease(v):
 t=np.clip(v,0,1)
 return t**3*(10-15*t+6*t*t)
def coords(o):
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 return v.reshape(-1,3)
def put(o,v):
 o.data.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
 o.data.update()
before={o.name:coords(o) for o in sc.objects if o.type=='MESH'}
# Retrieve the unaltered rear quarter vertices from the OBJ-based V47.
with bpy.data.libraries.load(str(Path('build/m47/Batmobile-V47-study.blend').resolve())) as (src,dst):
 dst.objects=[body.name]
donor=dst.objects[0]
base=coords(donor)
bpy.context.collection.objects.link(donor)
bpy.context.view_layer.update()
centers,peaks=trace(donor)
assert len(base)==len(before[body.name])
bpy.data.objects.remove(donor,do_unlink=True)
x,y,z=base.T
s=abs(y)
radius=np.hypot(x-66.88,z-15.125)
v=before[body.name].copy()
mask=(s>22)&(x>34)
v[mask]=base[mask]
# The overhead image spans about 1176 pixels at 235 mm length.
# Half spacing follows the ridge from the cockpit out to the two rear tips.
def target(x):
 return 30.55+.00157*np.maximum(0,x-32)**2
def interp(f):
 k=np.arange(-9,10)
 w=np.exp(-.5*(k/3.4)**2)
 return np.interp(x,stations,np.convolve(np.pad(f,9,mode='edge'),w/w.sum(),'valid'))
drop=interp(peaks)-z
delta=target(x)-interp(centers)
# Shift complete crest sections. Use the smooth OBJ shoulder below.
weight=ease((x-34)/18)*ease((s-22)/6)*ease((44-s)/7)*ease((z-18)/24)*ease((radius-18.85)/6)
v[:,1]+=np.sign(y)*weight*delta
# Draw the lower rib tips toward the center as seen in the plan photo.
rib=ease((radius-19)/6)*ease((x-59)/40)*ease((z-16)/15)*ease((s-25)/6)*ease((43-s)/4)
v[:,1]-=np.sign(y)*rib*.22*np.maximum(drop-1,0)
end=ease((x-94-.43*(z-24))/10)*ease((z-23)/6)*ease((s-29)/4)
v[:,0]-=end*sum(1.65*np.exp(-((z-h)/1.9)**2) for h in (30.5,36.8,43.7))
# One rounded return instead of V50's overlapping radial and vertical masks.
outer=ease((s-37)/10)*ease((x-79)/22)*ease((radius-19)/5)
v[:,1]-=np.sign(y)*outer*(2.2*ease((14-z)/11)+.007*np.maximum(0,z-14)**2)
v[:,0]-=outer*ease((x-97)/7)*.9
lip=(radius<18.8)&(s>30)
assert np.array_equal(base[lip],v[lip])
put(body,v)
bpy.context.view_layer.update()
new=trace(body)[0]
for a in range(40,117,5):
 k=(a-36)*2
 print('Y',a,*np.round([target(a),prev[k],new[k]],2))
for n,old in before.items():
 diff=np.any(coords(bpy.data.objects[n])!=old,axis=1)
 if diff.any(): assert n==body.name and old[diff,0].min()>34
print('LIP vertices fixed',lip.sum(),flush=True)
survey(body)
plan('after')
render('stern',(300,0,28),(77,0,28),118,(1400,780))
render('quarter',(244,-159,111),(74,0,25),151,(1400,850))
render('profile',(67,-300,28),(67,0,28),127,(1400,690))
render('rear',(211,-207,114),(25,0,22),212,(1400,800))
sc.display.shading.studio_light="paint.sl" if bpy.context.preferences.studio_lights.get("paint.sl") else sc.display.shading.studio_light
sc.display.shading.studiolight_rotate_z=1.65
render("raking",(127,-224,72),(71,0,27),125,(1350,694))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V51-study.blend'),compress=True)
