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
# Retrieve the unaltered rear quarter vertices from the OBJ-based V47.
with bpy.data.libraries.load(str(Path('build/m47/Batmobile-V47-study.blend').resolve())) as (src,dst):
 dst.objects=[body.name]
donor=dst.objects[0]
base=coords(donor)
assert len(base)==len(before[body.name])
bpy.data.objects.remove(donor,do_unlink=True)
x,y,z=base.T
s=abs(y)
radius=np.hypot(x-66.88,z-15.125)
v=before[body.name].copy()
mask=(s>22)&(x>34)
v[mask]=base[mask]
# One continuous outward rake along the OBJ spine. No terminal flare.
root=ease((x-42)/64)*ease((s-22)/6)*ease((42-s)/5)*ease((radius-19)/7)
rise=np.logaddexp(0,(z-26)/3)*3
v[:,1]+=np.sign(y)*root*.24*rise
# Roll the bumper corners and ease the upper shoulder into the wheel crown.
outer=ease((s-38.5)/9)*ease((x-79)/23)*ease((radius-19)/5)
v[:,1]-=np.sign(y)*outer*(2.3*ease((15-z)/12)+.010*np.maximum(0,z-15)**2)
v[:,0]-=outer*ease((x-97)/7)*.9
crown=ease((s-35)/11)*ease((x-35)/21)*ease((101-x)/20)*ease((radius-18.95)/4.2)*ease((z-19)/14)
v[:,2]-=crown*1.35
v[:,1]-=np.sign(y)*crown*1.32
# Bring out the existing four tips without changing the longitudinal spine.
end=ease((x-94-.43*(z-24))/10)*ease((z-23)/6)*ease((s-29)/4)
v[:,0]-=end*sum(1.78*np.exp(-((z-h)/1.88)**2) for h in (30.5,36.8,43.7))
# Relax high-frequency ripples on the donor shoulders. Fixed opening and trim.
m=body.data
edges=np.empty(2*len(m.edges),'i')
m.edges.foreach_get('vertices',edges)
i,j=edges.reshape(-1,2).T
i,j=np.r_[i,j],np.r_[j,i]
w=1/np.maximum(.1,np.linalg.norm(v[i]-v[j],axis=1))
den=np.maximum(np.bincount(i,w,minlength=len(v)),1e-6)
wt=ease((x-35)/14)*ease((s-34)/7)*ease((radius-18.8)/2)*ease((z-17)/11)*ease((100-x)/12)
for _ in range(8):
 avg=np.stack([np.bincount(i,w*col[j],minlength=len(v))/den for col in v.T],axis=1)
 v+=(avg-v)*wt[:,None]*.36
# Roll the last few mm of the shoulder inwards above the fixed tire opening.
roll=ease((x-45)/13)*ease((91-x)/12)*ease((s-35)/11)*ease((z-33.95)/3.6)
v[:,1]-=np.sign(y)*roll*2.75
# Ease the valley beside the central trunk continuously into the fin.
valley=ease((x-48)/26)*ease((102-x)/10)*ease((s-22.85)/6)*ease((35-s)/5)*ease((z-15)/6)*ease((39-z)/11)
v[:,2]+=2.45*valley*ease((radius-18.8)/5)
lip=(radius<18.8)&(s>30)
assert np.array_equal(v[lip],base[lip])
put(body,v)
# Thin the rolled rim over the nozzle by compressing its meridian about
# the opening. Leave the inner seat, lower pipes and louver bank alone.
q=coords(deck)
a,b,c=q.copy().T
r=np.hypot(b,c-14.8)
t=ease((a-86)/9)*ease((c-13)/5)*ease((20-r)/6)
pull=.52*np.maximum(0,r-9.7)*t
q[:,1]-=pull*b/np.maximum(r,.01)
q[:,2]-=pull*(c-14.8)/np.maximum(r,.01)
put(deck,q)
for n,old in before.items():
 new=coords(bpy.data.objects[n])
 diff=np.any(new!=old,axis=1)
 if diff.any():
  assert n in (body.name,deck.name)
  assert old[diff,0].min()>34
  print('EDIT',n,diff.sum(),old[diff].min(0),flush=True)
print('RIM radial reduction at r=12 mm',.52*(12-9.7),flush=True)
print('LIP max movement',abs(v[(radius<18.8)&(s>30)]-base[(radius<18.8)&(s>30)]).max(),flush=True)
render('stern',(300,0,28),(77,0,28),118,(1400,780))
render('quarter',(244,-159,111),(74,0,25),151,(1400,850))
render('profile',(67,-300,28),(67,0,28),127,(1400,690))
render('rear',(211,-207,114),(25,0,22),212,(1400,800))
sc.display.shading.studio_light="paint.sl" if bpy.context.preferences.studio_lights.get("paint.sl") else sc.display.shading.studio_light
sc.display.shading.studiolight_rotate_z=1.65
render("raking",(127,-224,72),(71,0,27),125,(1350,694))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V50-study.blend'),compress=True)
