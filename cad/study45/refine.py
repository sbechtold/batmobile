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
def edit():
 o=bpy.data.objects['V43 windshield roof and scoop']
 m=o.data
 v=np.empty(len(m.vertices)*3,dtype='f')
 m.vertices.foreach_get('co',v)
 x,y,z=v.reshape(-1,3).T
 y=abs(y)
 u=x-.015*y*y
 # Continue the donor crown across the joint, rounding into the flanks.
 cap=34.205-.00975*y*y+.33*ramp((2.05-y)/.82)*(1-ramp((u+29)/15))
 cap+=.64*ramp((y-16)/5)
 cap+=.30*ramp((u+29)/15)
 # Only the thin slots sit below the fair surface.
 floor=cap-slots(u,y)
 radius=1.44
 fair=np.maximum(z,floor)+np.maximum(0,radius-abs(z-floor))**2/(4*radius)
 transition=ramp((u+21)/5)
 fair=floor+(fair-floor)*transition
 weight=ramp((u+32.6+.003*y*y)/2.0)*ramp((-u-11)/2)*ramp((22.6-y)/2.7)
 z+=(fair-z)*weight
 m.vertices.foreach_set('co',v)
 m.update()
 bpy.context.view_layer.update()
detail('before')
edit()
new=sample()
report(new)
detail('after')
render('high',(-192,-119,195),(-51,0,19),150,(1450,1030))
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render('front',(-250,-204,132),(-4,0,22),242,(1452,820))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V45-study.blend'),compress=True)
