import trimesh as t,numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
from pathlib import Path
for ver in [120,121]:
 for end in ['front','rear']:
  m=t.load(Path('out'+str(ver))/('V%d-%s-snap.stl'%(ver,end)))
  for z in [15.62,15.74,15.86,15.96]:
   cut=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
   rings=[Polygon(p[:,:2]).buffer(0) for p in cut.discrete]
   rings=sorted([p for p in rings if .005<p.area<18],key=lambda p:-p.area)
   if not rings: continue
   ink=Polygon()
   for p in rings:ink=ink.symmetric_difference(p)
   letters=list(ink.geoms)
   gaps=[Polygon(r).minimum_rotated_rectangle for a in letters for r in a.interiors]
   width=min([np.linalg.norm(np.diff(np.array(g.exterior.coords),axis=0),axis=1).min() for g in gaps],default=0)
   paths=[a.buffer(-.21) for a in letters]
   print(ver,end,z,'islands',len(letters),'enclosed gaps',len(gaps),'smallest mm',round(width,3),'continuous 0.42 mm cores',sum(not g.is_empty and g.geom_type=='Polygon' for g in paths))
