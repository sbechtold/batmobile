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
def report(height):
 print('X relative to vent arc, columns Y = 0 4 8 12 16 19 22')
 for x in range(-42,-9):
  print(x,*[round(height(x+.015*y*y,y),2) for y in (0,4,8,12,16,19,22)])
old=sample()
report(old)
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
def detail(name):
 render(name,(-87,-136,81),(-20,0,32),77,(1260,655))
def ramp(t):
 u=np.clip(t,0,1)
 return u*u*(3-2*u)
def rect(x,y,a,b,r):
 u,v=abs(x)-a+r,abs(y)-b+r
 return np.minimum(np.maximum(u,v),0)+np.hypot(np.maximum(u,0),np.maximum(v,0))-r
def slots(u,y):
 stripe=rect(u+20.25,y-11.6,1.94,9.35,.64)
 flute=abs((y+.825)%1.65-.825)-.40
 return .22*ramp((.24-stripe)/.5)+.38*ramp((.17-np.maximum(flute,stripe+.42))/.34)
def smooth(a,axis,sigma):
 n=int(4*sigma)
 w=np.exp(-.5*(np.arange(-n,n+1)/sigma)**2)
 return np.apply_along_axis(lambda b:np.convolve(np.pad(b,n,mode='edge'),w/w.sum(),mode='valid'),axis,a)
def ease(v):
 t=np.clip(v,0,1)
 return t**3*(10-15*t+6*t*t)
def edit():
 # One continuous sheet in curved coordinates spans the old join.
 pitch=.125
 U=np.arange(-53,-11.5+pitch,pitch)
 Y=np.arange(-27,27+pitch,pitch)
 u,y=np.meshgrid(U,Y,indexing='ij')
 x=u+.015*y*y
 s=abs(y)
 # V45 is symmetric. Sample from the center outward.
 half=np.array([[old(a+.015*b*b,b) for b in Y[len(Y)//2:]] for a in U])
 h=np.hstack((half[:,1:][:,::-1],half))
 # Recover the unvented outer hood. Filter lengthwise across the old edge,
 # then laterally through the gutters. Keep the dorsal line and slit pattern.
 recess=slots(u,s)
 raw=h+recess
 longitudinal=smooth(raw,0,1.8/pitch)
 rounded=smooth(longitudinal,1,1.12/pitch)
 blend=ease((u+47)/11)*ease((-u-12.0)/3.5)*ease((26-s)/4)
 surface=smooth(longitudinal,1,.46/pitch)
 surface=longitudinal+(surface-longitudinal)*ease((s-2)/3)
 surface+=(rounded-surface)*ease((s-12)/7)
 # Eliminate the slight dip at the center by extending the height at U -37.
 center=34.60-.004*(u+37)
 surface+=(center-surface)*ease((1.42-s)/.95)*ease((-u-13)/5)
 z=h+blend*(surface-raw)
 # Feather into original surfaces outside the visible junction.
 edge=np.minimum(np.minimum(u+53,-11.5-u),27-s)
 z+=.007*ease(edge/1.8)-.009*ease((1.4-edge)/1.4)
 for o in objects:
  m=o.data
  v=np.empty(len(m.vertices)*3,dtype='f')
  m.vertices.foreach_get('co',v)
  a,b,c=v.reshape(-1,3).T
  q=a-.015*b*b
  t=ease((q+49)/6)*ease((-q-13)/2.8)*ease((25.2-abs(b))/3)*ease((c-24)/5)
  if np.any(t):
   c-=t*1.65
   m.vertices.foreach_set('co',v)
   m.update()
 mesh=bpy.data.meshes.new('Continuous hood and cowl')
 verts=np.stack([x,y,z],axis=-1).reshape(-1,3)
 ids=np.arange(x.size).reshape(x.shape)[:-1,:-1].ravel()
 faces=ids[:,None]+np.array([0,len(Y),len(Y)+1,1])
 mesh.from_pydata(verts.tolist(),[],faces.tolist())
 mesh.materials.append(bpy.data.objects['V43 windshield roof and scoop'].data.materials[0])
 mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
 mesh.update()
 panel=bpy.data.objects.new(mesh.name,mesh)
 bpy.context.collection.objects.link(panel)
 objects.append(panel)
 bpy.context.view_layer.update()
def slope(f):
 for y in (0,4,8,12,16,19,21):
  u=np.arange(-36,-24.99,.125)
  h=np.array([f(i+.015*y*y,y) for i in u])
  print('Y',y,'peak slope step',round(abs(np.diff(h,2)/.125).max(),5),'span',round(np.ptp(h),4),flush=True)
slope(old)
detail('before')
edit()
new=sample()
report(new)
slope(new)
detail('after')
render('high',(-192,-119,195),(-51,0,19),150,(1450,1030))
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render('front',(-250,-204,132),(-4,0,22),242,(1452,820))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V46-study.blend'),compress=True)
