from light import *
import shapely as sh
def estimate(p):
 t0=t.load(p)
 m=M(t0);print(p,flush=True)
 # 0.16 mm layer, approximate perimeter bands and solid inclines
 def poly(x):
  rings=[sh.Polygon(q) for q in m.slice(float(x)).to_polygons() if len(q)>2]
  return sh.symmetric_difference_all([r.buffer(0) if not r.is_valid else r for r in rings]).simplify(.025)
 a=[poly(z) for z in np.arange(.08,52.42,.16)]
 for loops,infill in [(3,.12),(3,.08),(2,.08)]:
  tot=0
  for i,f in enumerate(a):
   core=f.buffer(-.42*loops,quad_segs=2).intersection(a[i-4]).intersection(a[i+5]) if i>=4 and i+5<len(a) else sh.Polygon()
   tot+=.16*(f.area-core.area*(1-infill))
  print(loops,infill,round(tot/1000,2),flush=True)
 # downward-facing projected areas by angle from horizontal
 nz=-t0.face_normals[:,2]
 print([round((np.where(nz>np.cos(np.deg2rad(u)),nz,0)*t0.area_faces).sum()) for u in (10,30,40,44)])
if __name__=='__main__':
 for p in sys.argv[1:]:estimate(p)
