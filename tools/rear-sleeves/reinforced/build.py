"""Run from the folder containing Batmobile-V174-Complete.zip after Trial A extract.py."""
from pathlib import Path
import math, re, hashlib, zipfile
import numpy as np, trimesh as tm, manifold3d as m
P=Path(__file__).resolve().parent
trial=P.parent/'trial'
out=P/'out';out.mkdir(exist_ok=True)
# Use the same frozen Trial A definitions and source parts, and avoid writing into that kit.
src=(trial/'build.py').read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='6ce5a2269ac3a1d92498cfecd9ebcb5272c133e35546efa0f1ba1eaf6ca6182c'
exec(src[src.index('M=m.Manifold'):src.index("save('Jig'")].replace('P/\'data\'','trial/\'data\''))
exec((trial/'shell.py').read_text().split('for s in [-1,1]:')[0])
print('Shell verified',hashlib.sha256(buf).hexdigest())
def revised(d):
 # Flat thrust land and relieved skirt. No chamfer on the bearing side.
 sl=rod(12.87,30.60,d/2)+rod(16.10,16.53,3.45)
 sl+=rod(15.30,19.10,6.26)-rod(15.0,16.50,5.32)
 # Clearance for a 2 mm shank, 90 degree cone. OD4 x 6 screw face is at radius 6.03.
 cut=zrod(0,S,1.5,6.1,1.06)+zrod(0,S,5.03,8.03,1,4)
 return sl-hexbar(12,31,4.3)-cut
def seat(t,datum):
 # Intersect the countersink triangles with the cone band of a nominal 4 mm head.
 a=t.to_mesh64();tr=a.vert_properties[a.tri_verts,:3]
 mask=(np.abs(np.hypot(tr[:,:,0],tr[:,:,1]-S)-(tr[:,:,2]-datum))<.00001).all(axis=1)
 band=clip(clip(tr[mask],2,datum+1,1),2,datum+2,-1)
 return np.linalg.norm(np.cross(band[:,1]-band[:,0],band[:,2]-band[:,0]),axis=1).sum()/2
# Full rotating envelope, both axial limits and travel between them.
fixed=base+caps[0]+caps[1]+get('cover')+get('cup-mount')
for b in bolts:fixed+=b
for a,b,r in [(15.15,19.25,6.27),(12.72,30.75,3.01),(15.05,19.35,6.36)]:
 check(fixed,pair(rod(a,b,r,192)),'stationary frame')
 for s in [-1,1]:
  for down in (False,True):
   gap=distance(p,a,b,s,down)-r
   assert gap>0
   print('Y',a,b,'radius',r,'side',s,'drop' if down else 'installed','radial envelope margin',round(gap,4))
for d in (5.90,5.95,6.00):
 part=revised(d)
 screw=head(S,6.03)
 print('Diameter',d,'Volume A/B',round(makeSleeve(d).volume(),3),round(part.volume(),3))
 print('Cone area within modeled screw head A/B mm2',round(seat(makeSleeve(d),3.96),3),round(seat(part,4.03),3))
 assert seat(part,4.03)>seat(makeSleeve(d),3.96)
 check(part,ax,'shaft')
 check(part,screw,'M2')
 # Both collars rotate with the axle. Check total travel and clearance to the re-used parts.
 for name in ['Rim-PETGrear-1','Rim-PETGrear1','V106-axle-14T','V102-compound-7T']:
  check(pair(part),get(name),name)
 # Section equality tests for unchanged journals, shaft flats and the wheel end.
 for l,h in [(12.87,16.04),(19.11,30.60)]:
  segment=rod(l,h,4.90)
  assert abs(((part-makeSleeve(d))^segment).volume())<1e-6
  assert abs(((makeSleeve(d)-part)^segment).volume())<1e-6
 # Gauge flush face and flat journal shoulder.
 a=part.to_mesh64();tr=a.vert_properties[a.tri_verts,:3]
 flat=tr[np.all(abs(tr[:,:,1]-16.1)<1e-6,axis=1)]
 land=np.linalg.norm(np.cross(flat[:,1]-flat[:,0],flat[:,2]-flat[:,0]),axis=1).sum()/2
 assert abs(land-np.pi*(3.45**2-(d/2)**2))<.01
 print('Flat shoulder mm2',round(land,3))
 for shift in (-.15,0,.15):
  for piece in [part,screw]:
   check(pair(piece).translate((0,shift,0)),pair(br),'bearing')
 # Long neck down. Support the outside collar shelf. Keep bearing recess open upward.
 save('Sleeve-B-%.2f'%d,part,(-90,0,0))
 if d==5.95:save('Reference-A',makeSleeve(d),(-90,0,0))
print('Flat thrust faces Y +/-16.10. Fixed bearing centers +/-14.45. Total travel 0.30.')
