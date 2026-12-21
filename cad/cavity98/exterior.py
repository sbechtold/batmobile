import bpy,numpy as np
from mathutils.bvhtree import BVHTree
def load(path):
 bpy.ops.wm.stl_import(filepath=path)
 o=bpy.context.object
 return BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
old=load('v97/Batmobile-V95-shell.stl')
new=load('build/m98/Batmobile-V98-shell.stl')
def rays(A,B,coord,direction):
 count=0;delta=0
 for x in A:
  for y in B:
   p=coord(x,y)
   a=old.ray_cast(p,direction)[3]
   b=new.ray_cast(p,direction)[3]
   if a is None and b is None: continue
   assert a is not None and b is not None,(p,a,b)
   delta=max(delta,abs(a-b));count+=1
 print('Exterior',direction,'hits',count,'max depth change mm',delta,flush=True)
 assert delta<.0001
X=np.arange(-113.913,114,.25);Y=np.arange(-48.913,49,.25);Z=np.arange(.087,53,.25)
rays(X,Y,lambda x,y:(x,y,60),(0,0,-1))
for k in (-1,1):
 rays(Y,Z,lambda y,z:(120*k,y,z),(-k,0,0))
 rays(X,Z,lambda x,z:(x,55*k,z),(0,-k,0))
for t in [old,new]:
 area=0;mx=0
 for x in np.arange(-84.95,-54.5,.1):
  for y in np.arange(-16.75,16.8,.1):
   p,n,i,d=t.ray_cast((x,y,-1),(0,0,1))
   if p and p.z>3.51:
    mx=max(mx,p.z)
    if n.z<-.7072:area+=.01
 print('Front bay projected underside shallower than 45 degrees above plate seat, mm2',round(area,2),'max pocket depth',mx)
