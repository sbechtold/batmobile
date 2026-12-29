"""Rear conversion E. Run beside Batmobile-V174-Complete.zip after Trial A extraction."""
import numpy as np,math,hashlib,zipfile,trimesh as tm,manifold3d as m
from pathlib import Path
from itertools import combinations
P=Path(__file__).resolve().parent
trial=P.parent/'trial'
out=P/'parts';out.mkdir(exist_ok=True)
src=(trial/'build.py').read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='6ce5a2269ac3a1d92498cfecd9ebcb5272c133e35546efa0f1ba1eaf6ca6182c'
exec(src[src.index('M=m.Manifold'):src.index('def head')].replace("P/'data'","trial/'data'"))
exec((trial/'shell.py').read_text().split('for s in [-1,1]:')[0])
print('V174 shell verified',hashlib.sha256(buf).hexdigest())
base=get('V160-chassis')-pair(box(-6.1,6.1,12.26,17.65,-6.72,1))
caps=[];bolts=[];pads=[]
# bearing centered at 14.45, pocket 3.10, outer lip 1.15, inward shoulder gap .075
for side in [-1,1]:
 pad=box(-6.48,6.48,11.75,17.15,-6.85,6.50)
 # chamfer the upper outer roof edge
 pad-=box(-10,10,0,8,0,8).rotate((45,0,0)).translate((0,17.15,5.65))
 boltside=[(6.85,12.27),(-6.85,12.27) if side==-1 else (-4.55,10.98)]
 for x,y in boltside:
  if x==-4.55:pad+=box(-6.48,-2.40,9.35,12.6,-6.85,4)+(zrod(-4.55,10.98,-6.85,4,2.13)^box(-6.48,-2.40,8.85,13.5,-7,5))
  else:
   ear=box(4.4,6.85,10.14,14.45,-6.85,4)+zrod(6.85,12.27,-6.85,4,2.13)
   pad+=ear if x>0 else ear.mirror((1,0,0))
  pad-=zrod(x,y,-4.7,.2,.825)+zrod(x,y,-.01,7,1.16)+zrod(x,y,4,7,2.13)
  bolts.append(zrod(x,y*side,-4,4,1)+zrod(x,y*side,4,6,2))
 pad-=rod(12.9,16,5.06)+rod(11.90,18,4.50)+rod(7,12,3.23)
 if side==-1:pad=mir(pad)
 pads.append(pad)
 caps.append(pad^box(-12,12,-18,18,0,9))
 base+=pad^box(-12,12,-18,18,-7,0)
br=rod(12.95,15.95,5)-rod(12.9,16,3)
hub=get('V106-axle-14T')
gear=(hub^box(-8,8,-2.34838,4,-8,8))+rod(-5.69839,-2.34837,4.35)
ax=rod(-30.6,30.6,2.95)+hexbar(-43,43,4)-pair(rod(37.5,44,.825))
stop=rod(12.17,12.875,3.45)+M.cylinder(.08,2.95,3.45,128).rotate((-90,0,0)).translate((0,12.09,0))
rotor=gear+ax+pair(stop)
for n,k,r in [('Chassis-E',base,(0,0,0)),('Cap-Straight',caps[0],(90,0,0)),('Cap-Offset',caps[1],(-90,0,0)),('Axle-14T',rotor,(0,0,0))]:
 print(n,k.bounding_box(),len(k.decompose()))
 save(n,k,r)
fixed=dict(base=base,straight=caps[0],offset=caps[1],cover=get('cover'),compound=get('V102-compound-7T'),bearing=pair(br),coverbolt=get('M2-cover-62.85'))
for (i,a),(j,b) in combinations(fixed.items(),2):
 if (i,j)!=('base','coverbolt'):check(a,b,(i,j))
for bolt in bolts:
 for k,b in fixed.items():
  if k!='base':check(bolt,b,k)
for k,b in fixed.items():
 if k!='compound':check(rotor,b,'rotor vs '+k)
for side in [-1,1]:
 for a,b,r in [(0,6.4,6.31),(6.4,12.99,3.46),(12.90,16,5),(16,30.73,2.95),(30.73,32.87,2.31)]:
  gap=min(distance(p,a,b,side,d)-r for d in [False,True]);assert gap>.3;print("shell",side,a,b,gap)
 for x,X,y,Y,Z in [(-6.48,6.48,11.75,16.30,6.5),(-6.48,6.48,16.30,16.72,6.50),(-6.48,6.48,16.72,17.15,6.08),(-9.1,9.1,8.85,14.45,6)]:
  t=clip(clip(clip(clip(p,1,y*side,side),1,Y*side,-side),0,x,1),0,X,-1)
  print('roof gap',t[:,:,2].min()-Z if len(t) else 'open')
  assert len(t)==0 or t[:,:,2].min()-Z>.30
# total bearing end float bounded by the 3.10 sockets, +/-0.125 for the shaft
for b in bolts:
 check(b,pair(rod(11.965,13,3.45)),'shoulder/bolt')
 check(b,rod(-31,31,2.95),'journal/bolt')
for s in [-.125,0,.125]:
 check(rotor.translate((0,s,0)),base+caps[0]+caps[1]+get('cover'),'housing')
 check(rotor.translate((0,s,0)),pair(br).translate((0,.4*s,0)),'bearing')
d=get('V102-compound-7T').translate((0,-4.80161,0))
driven=rotor^box(-7,7,-6,12,-7,7)
near=(base+caps[1]+bolts[-1])^box(-26,2,-3,14,-8,8)
for shift in [-.125,0,.125]:
 for angle in np.arange(0,360/7,.5):
  compound=d.rotate((angle,0,0)).translate((0,4.80161,0))
  bevel=driven.rotate((0,-angle/2,0)).translate((0,shift,0))
  check(compound,bevel,('teeth',angle,shift))
  if shift==0:check(compound,near,('walls',angle))
print('309 positions without driven tooth overlap, 103 compound vs mount')
for b in bolts:
 x,y,z,X,Y,Z=b.bounding_box()
 x=(x+X)/2;y=(y+Y)/2
 check(zrod(x,y,-4.5,.01,.82),base,'pilot')
 check(zrod(x,y,0,18,1.05),caps[0]+caps[1]+get('cover'),'driver')
 print('M2 pilot and drive path',round(x,2),round(y,2))
for i in [0,1]:
 check(caps[i],pair(rod(12.90,16,5)),'bearing installation width')
for n in ['Chassis-E','Cap-Straight','Cap-Offset','Axle-14T']:
 w=tm.load(out/(n+'.stl'))
 print(n,'watertight',w.is_watertight,'euler',w.euler_number,'edges',len(w.edges_unique))
 assert w.is_watertight and w.is_volume and w.is_winding_consistent
q=np.frombuffer(buf,np.uint8,offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3,3)
q=q[(q[:,:,0].max(1)>50)&(q[:,:,0].min(1)<84)].astype(float)-[66.88,0,10.125]
for s in [-1,1]:
 margin=distance(q,32.875,47.845,s)-15.125
 print('V175 rear tire cylinder margin',s,round(margin,3))
 assert margin>1
check(pair(rod(32.875,47.845,15.125)),base,'tire envelope')
# Short optional print for confirming fits at both seats.
jig=base^box(-12,10,-18,18,-11,11)
save('Optional-Seat-Test',jig)
# Shaft, bore shoulder and tooth checks at all fourteen teeth.
for k in range(14):
 pose=driven.rotate((0,-360*k/14,0))
 check(pose,fixed['compound'],'tooth clock')
for label,vol in [('bearing seat',pair(rod(12.9,16,5))),('shoulder',pair(rod(11.965,13,3.45))),('shaft',rod(-30.73,30.73,2.95))]:
 check(vol,base+caps[0]+caps[1],label)
 print('Continuous rotating envelope clear',label)
