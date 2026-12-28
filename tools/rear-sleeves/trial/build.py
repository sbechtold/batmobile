"""Rear bench parts. Run extract.py first on V174 full assembly in Blender 4.3."""
from pathlib import Path
import numpy as np,manifold3d as m,trimesh as tm,math
from itertools import combinations
P=Path(__file__).resolve().parent
out=P/'parts';out.mkdir(exist_ok=True)
M=m.Manifold
def get(n):
 d=np.load(P/'data'/(n+'.npz'))
 a=M(m.Mesh64(d['v'],d['f'].astype('uint64')))
 assert a.status()==m.Error.NoError
 return a
def box(x,X,y,Y,z,Z):return M.cube((X-x,Y-y,Z-z)).translate((x,y,z))
def zrod(x,y,z,Z,r,R=None):return M.cylinder(Z-z,r,r if R==None else R,96).translate((x,y,z))
def rod(a,b,r,n=128):return M.cylinder(b-a,r,r,n).rotate((-90,0,0)).translate((0,a,0))
def hexbar(a,b,w):return rod(a,b,w/math.sqrt(3),6)
def mir(t):return t.mirror((0,1,0))
def pair(t):return t+mir(t)
def check(a,b,label):
 v=(a^b).volume()
 if v>1e-5:raise ValueError('CLASH',label,round(v,6),(a^b).bounding_box())
 return max(0,v)
def save(n,t,rot=(0,0,0)):
 t=t.rotate(rot)
 a=t.to_mesh()
 q=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=True)
 q.apply_translation(-q.bounds[0]);file=out/(n+'.stl');q.export(file)
 w=tm.load(file)
 assert w.is_volume and w.body_count==1;print(n,w.is_volume,w.body_count,w.extents.round(3))
def head(y,h):
 return zrod(0,y,h-6,h-1,1)+zrod(0,y,h-1,h,1,2)
def sink(y,h):
 return zrod(0,y,1.5,h,1.15)+zrod(0,y,h-1,h+2,1.09,4.09)
G=-3.55;S=17.20
ax=hexbar(-43,43,4)-pair(rod(37.5,44,.825))
for y,h in [(G,5.1),(S,6.05),(-S,6.05)]:ax-=zrod(0,y,h-6.22,3,.825)
# Cosmetic and assembly fit test, shoulders separated by 32.20, bearing outer faces at +/-15.95.
def makeSleeve(d):
 sl=rod(12.87,30.60,d/2)+rod(16.10,16.57,3.45)+rod(16.55,19.0,5.35)
 sl+=box(-2.02,2.02,16.40,18.78,4.15,6.05)
 return sl-hexbar(12,31,4.3)-sink(S,6.05)
sl=makeSleeve(5.95)
br=rod(12.95,15.95,5)-rod(12.9,16,3)
# Preserve tooth triangles. Rebuild upper hub over the old locator.
gear=get('V106-axle-14T')
gear+=box(-2.2,2.2,-5.69,-1.46,2.7,5.1)
gear+=box(-1,1,-4.85,-2.86,2.14,3)
gear-=hexbar(-5.38,-1.3,4.30)
gear-=sink(G,5.1)
base=get('V160-chassis')
base-=pair(box(-6.1,6.1,12.26,17.65,-6.72,1))
# open outer bearing socket with inboard axial stops
caps=[];bolts=[]
for side in [-1,1]:
 # common bearing seat
 pad=box(-6.48,6.48,12.401,14.82,-6.85,6.50)
 boltside=[(6.85,12.27),(-6.85,12.27) if side==-1 else (-4.55,11.36)]
 for x,y in boltside:
  if x==-4.55:pad+=box(-6.48,-2.60,9.22,12.6,-6.85,4)
  else:pad+=box(min(x-2.25,-5 if x>0 else -9.1) if x<0 else 4.4,9.1 if x>0 else -4.4,10.14,14.45,-6.85,4)
  pad-=zrod(x,y,-4.7,.2,.825)+zrod(x,y,-.01,7,1.16)+zrod(x,y,4,7,2.13)
  bolts.append(zrod(x,y*side,-4,4,1)+zrod(x,y*side,4,6,2))
 pad-=rod(12.95,16,5.06)+rod(7,16,3.24)
 if side==1:pad-=rod(7,12.95,4.1)
 if side==-1:pad=mir(pad)
 cap=pad^box(-12,12,-17,17,0,9)
 caps.append(cap)
 base+=pad^box(-12,12,-17,17,-7,0)
jig=base^box(-25,12,-18.7,18.7,-11,15)
save('Jig',jig)
save('SpringCap',caps[0],(90,0,0));save('DriveCap',caps[1],(-90,0,0))
save('Axle',ax)
save('Sleeve',sl,(90,0,0));save('Bicone',gear,(90,0,0))
fixed=dict(base=base,neg=caps[0],pos=caps[1],cover=get('cover'),compound=get('V102-compound-7T'),bearing=pair(br),cup=get('cup-mount'),coverbolt=get('M2-cover-62.85'))
for (i,a),(j,b) in combinations(fixed.items(),2):
 if (i,j)!=("base","coverbolt"):check(a,b,(i,j))
for b in bolts:
 for k in ['pos','neg','bearing','cup','coverbolt','cover','compound']:check(b,fixed[k],(b.bounding_box(),k))
for t in [-.15,0,.15]:
 for k,a in dict(sleeves=pair(sl),screws=pair(head(S,6.05)),gear=gear,ghead=head(G,5.1),axle=ax).items():
  for j,b in fixed.items():
   if j!='compound' or k!='gear':check(a.translate((0,t,0)),b,(t,k,j))
check(sl,br,'sleeve')
check(head(S,6.05),sl,'head-sleeve')
check(head(G,5.1),gear,'head-gear')
check(get('cup-hub'),gear,'cuphub')
check(get('cup-hub'),head(G,5.1),'cuphub-screw')
save('Chassis',base)
check(ax,gear,'gear-hex')
check(ax,sl,'sleeve-hex')
check(pair(sl),get('cup-mount'),'springgap')
for i in [0,1]:
 check(caps[i],rod(-15,15,3.05),'neck')
# Continuous rotational envelopes, sampled in narrow Y bands
def sweep(y0,y1,r,sh=.15):return rod(y0-sh,y1+sh,r,160)
stationary=base+caps[0]+caps[1]+pair(br)+get('cover')+get('cup-mount')
for k,t in [('collar',sweep(16.4,19,6.43)),('neck',sweep(12.87,30.6,2.99)),('head',sweep(15.2,19.2,6.38)-rod(14,20,5.04))]:
 check(stationary,pair(t),k)
for y in np.arange(-2,2,.05):
 r=(4.05+abs(y)-.05 if abs(y)>1.05 else .04)
 solid=sweep(S+y,S+y+.05,6.39)-rod(14,20,max(.01,r))
 check(stationary,pair(solid),'screw envelope')
for name,o in fixed.items():
 if name not in ['compound','cup','bearing']:check(o,sweep(-5.7,-1.45,5.63),name+' gear')
for n in [5.90,6.00]:save('Sleeve%.2f'%n,makeSleeve(n),(90,0,0))
# Swept mesh sample over a full tooth period at both stops and center.
d=get('V102-compound-7T').translate((0,-4.80161,0))
for shift in [-.15,0,.15]:
 for angle in np.arange(0,360/7,.5):
  compound=d.rotate((angle,0,0)).translate((0,4.80161,0))
  bevel=(gear+head(G,5.1)).rotate((0,-angle/2,0)).translate((0,shift,0))
  check(compound,bevel,('teeth',angle,shift))
  if shift==0:
   check(compound,base+caps[1]+bolts[-1],'compound to mount')
print('309 gear samples passed')
# Smaller heads or a deep seat change the axial clearances. Check nominal 4 mm heads fully seated.
for offset in [-.15,0,.15]:
 for y,h in [(G,5.1),(S,6.05),(-S,6.05)]:
  bolt=head(y,h-.09)
  check(bolt,gear if y==G else pair(sl),'head seat')
  for k,b in fixed.items():
   check(bolt.translate((0,offset,0)),b,'seated '+k)
for a in [5.90,5.95,6.00]:
 for dy in [-.15,0,.15]:
  part=pair(makeSleeve(a)).translate((0,dy,0))
  check(part,pair(br),'bearing journal')
print('Head seats and all three journal options passed nominal checks')
