import bpy,numpy as np
from mathutils.bvhtree import BVHTree
for ver,path in [('V87','m87'),('V88','m88')]:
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
 assert not hits
 for side in [-1,1]:
  line=[]
  for h in np.arange(19.,53,.2):
   line.append(max(t.ray_cast((120,side*y,h),(-1,0,0),27)[0].x if t.ray_cast((120,side*y,h),(-1,0,0),27)[0] else 90 for y in np.arange(29,46,.2)))
  from scipy.signal import find_peaks
  peaks=find_peaks(line,prominence=.65)[0]
  assert len(peaks)==(4 if ver=="V87" else 3)
  print(ver,side,'profile peaks (z,x)',[(round(float(19+.2*i),2),round(line[i],2)) for i in peaks])
