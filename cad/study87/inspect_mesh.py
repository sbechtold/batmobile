import bpy,numpy as np
from mathutils.bvhtree import BVHTree
for ver,path in [('V86','full86'),('V87','m87')]:
 bpy.ops.wm.stl_import(filepath=f'build/{path}/Batmobile-{ver}-exterior-proof.stl')
 m=bpy.context.object.data
 v=np.empty(len(m.vertices)*3,'f')
 m.vertices.foreach_get('co',v)
 v=v.reshape(-1,3)
 f=np.empty(len(m.loops),'i')
 m.loops.foreach_get('vertex_index',f)
 f=f.reshape(-1,3)
 x,y,z=v.T
 mask=((x>47)&(z>17))|((x>-35)&(x<4)&(z<22))
 f=f[mask[f].any(axis=1)]
 t=BVHTree.FromPolygons(v,f,all_triangles=True)
 hits=[(a,b) for a,b in t.overlap(t) if a<b and set(f[a]).isdisjoint(f[b])]
 print(ver,'nonadjacent triangle intersections in review zones',len(hits))
 def cast(x,z,sgn=1):
  return abs(t.ray_cast((x,60*sgn,z),(0,-sgn,0))[0].y)
 for sgn in [1,-1]:
  samples=[(-29,7.8,11.5),(-24,8.5,12.5),(-15,10,15),(-12,10,15),(-5,8,17)]
  gaps=np.array([cast(x,h,sgn)-cast(x,z,sgn) for x,z,h in samples])
  print(ver,sgn,'side panel minus recess mm',gaps.round(3))
  if ver=='V87':assert (gaps<4).all() and (gaps>1.5).all()
 assert not hits
 # A horizontal scan of the inside skin above the deck, before the
 # trailing scallops. Compare short wavelength offsets on both sides.
 for sign in (-1,1):
  for label,X,Z in [('root',np.arange(60,80,.2),np.arange(29,34,.5)),('folds',np.arange(81,97,.2),np.arange(31,44,.5))]:
   lines=[]
   for h in Z:
    line=[]
    for xi in X:
     hit=t.ray_cast((xi,sign*22,h),(0,sign,0),26)[0]
     if hit is None:break
     line.append(abs(hit.y))
    if len(line)==len(X):lines.append(line)
   residual=np.abs(np.diff(lines,n=2,axis=1))/2
   print(ver,sign,label,'rows',len(lines),'median / p95 chord deviation (um)',np.round(np.percentile(residual,[50,95])*1000,3))
