"""Trial C rear sleeve. Run with the same inputs and dependencies as Trial B."""
from pathlib import Path
import hashlib,zipfile,math,io
import numpy as np, trimesh as tm, manifold3d as m
P=Path(__file__).resolve().parent
trial=P.parent/'trial'
out=P/'out';out.mkdir(exist_ok=True)
src=(trial/'build.py').read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='6ce5a2269ac3a1d92498cfecd9ebcb5272c133e35546efa0f1ba1eaf6ca6182c'
exec(src[src.index('M=m.Manifold'):src.index("save('Jig'")].replace('P/\'data\'','trial/\'data\''))
exec((trial/'shell.py').read_text().split('for s in [-1,1]:')[0])
print('V174 shell hash verified',hashlib.sha256(buf).hexdigest())
# S is measured on the axle, from the car center. H is measured radially from the axle center.
S=18.30;H=2.75
def sleeve(d):
 blank=rod(12.87,30.60,d/2)+rod(16.10,16.53,3.45)
 tool=zrod(0,S,-4,2,1.09)+zrod(0,S,H-1,H,1,2)+zrod(0,S,H-0.001,5,2.04)
 return blank-hexbar(12,31,4.3)-tool
# Ø1.65 pilot tapped by the screw, with a clearance mouth so the cone seats on the sleeve.
ax=hexbar(-43,43,4)-pair(rod(37.5,44,.825))-zrod(0,G,-1.12,3,.825)
ax-=pair(zrod(0,S,-3,2.5,.825)+zrod(0,S,1.52,3,.83,2.31))
screw=head(S,H)
fixed=base+caps[0]+caps[1]+get('cover')+get('cup-mount')
for b in bolts:fixed+=b
for lo,hi,r in [(12.72,30.75,3.01),(15.95,16.68,3.46),(16.15,20.45,3.41)]:
 check(fixed,pair(rod(lo,hi,r,192)),'frame')
for y in [-.15,0,.15]:
 check(pair(screw).translate((0,y,0)),pair(br),'bearing vs M2')
 check(ax.translate((0,y,0)),fixed,'axle vs frame')
check(gear,ax,'gear')
check(screw,ax-zrod(0,S,-2.01,2.01,1.001),'thread outside pilot zone')
save('Rear-axle-C',ax)
for d in [5.90,5.95,6.00]:
 part=sleeve(d)
 check(part,screw,'seat')
 check(part,ax,'axle')
 for y in [-.15,0,.15]:
  check(pair(part).translate((0,y,0)),pair(br),'journal')
  check(pair(part).translate((0,y,0)),fixed,'frame')
 a=part.to_mesh64();tr=a.vert_properties[a.tri_verts,:3]
 flat=tr[np.all(abs(tr[:,:,1]-16.1)<1e-6,axis=1)]
 land=np.linalg.norm(np.cross(flat[:,1]-flat[:,0],flat[:,2]-flat[:,0]),axis=1).sum()/2
 assert abs(land-np.pi*(3.45**2-(d/2)**2))<.01
 cone=tr[(abs(np.hypot(tr[:,:,0],tr[:,:,1]-S)-(tr[:,:,2]-.75))<1e-5).all(axis=1)]
 area=np.linalg.norm(np.cross(cone[:,1]-cone[:,0],cone[:,2]-cone[:,0]),axis=1).sum()/2
 print('Nominal OD, square land area, cone surface (mm2)',d,round(land,3),round(area,3))
 save('Sleeve-C-%.2f'%d,part,(-90,0,0))
# Exact cylindrical-sweep bound per Y slab. At any screw station u the flat circular head
# and the opposite shank end sweep sqrt(h^2 + R^2 - u^2). Thread crests treated as solid.
for s in [-1,1]:
 for down in [False,True]:
  neck=distance(p,12.72,30.75,s,down)-3
  shoulder=distance(p,15.95,16.68,s,down)-3.45
  # The whole screw sweep fits within the larger opening up to station 19.46.
  wide=distance(p,16.15,19.46,s,down)
  slot=distance(p,19.46,20.45,s,down)
  u=19.46-S-.15
  worst=math.sqrt(max(4+H**2,1+(6-H)**2)-u**2)
  print('Side',s,'drop' if down else 'installed','neck / shoulder / inboard / throat radial margins',np.round([neck,shoulder,wide-math.hypot(H,2),slot-worst],4))
  assert min(neck,shoulder,wide-math.hypot(H,2),slot-worst)>0
  print('Middle at 24 mm, balanced seat interference at screw center',round(math.hypot(H,2)-distance(p,23.999,24.001,s,down),3))
  print('Surface seat at 3 mm radius, head interference at 19.50',round(math.sqrt(13-(19.5-S-.15)**2)-distance(p,19.499,19.501,s,down),3))
print('Bearing center 14.45, face 15.95, stop 16.10. End travel 0.30 total.')
# Preserve world coordinates for illustration.
for name,shape in [('sleeve',sleeve(5.95)),('shaft',ax),('bearing',br),('screw',screw-zrod(0,S,H-.65,H+.2,.87).translate((0,0,0))),('gear',gear)]:
 a=shape.to_mesh();tm.Trimesh(a.vert_properties[:,:3],a.tri_verts).export(out/(name+'-view.stl'))
