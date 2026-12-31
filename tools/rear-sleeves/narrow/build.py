"""I narrow wheel conversion. Run from directory with V174 release ZIP, using prepared E trial/data."""
from pathlib import Path
import hashlib
here=Path(__file__).resolve().parent
flat=here.parent/'flat'/'build.py'
assert hashlib.sha256(flat.read_bytes()).hexdigest()=='7a214808b7ec33aae6660c1ef13a968604f1cabbdd4741fcbe483801d2ac373c'
__file__=str(flat)
exec(flat.read_text().split(" save(['Cap-Straight")[0])
out=here/'parts';out.mkdir(exist_ok=True)
# Bearing faces at 12.95. A 5.50 blind socket ends 17.20 from center.
end=(rod(11.70,32.85,2.95)+rod(11.70,12.4,3.065)+rod(12.30,12.95,3.45)+hexbar(30,43,4))-rod(37.5,44,.825)-hexbar(11,17.20,4.2)
old=get('M2-locator')
station=(old.bounding_box()[1]+old.bounding_box()[4])/2
G=station+.475-.15
shaft=hexbar(-17.1,17.1,4)-zrod(0,G,.9,2.3,1.125)
save('Sleeve-I',end,(90,0,0))
save('Hex-I',shaft)
print('locator',station,'pilot offset',G,'from short end',17.1+G)
print('E chassis F caps V106 14T V102 7T V105 seats V175 wheel envelope')
fixed=base+caps[0]+caps[1]+get('cover')
for b in bolts:fixed+=b
hub=get('V106-axle-14T')
hc=get('cup-hub')
spring=lambda lo,hi:rod(lo,hi,3)-rod(lo-.01,hi+.01,2.5)
def move(o,y):return o.translate((0,y,0))
check(pair(br),fixed,'bearing vs mount')
# Include pocket limits and seated nominal. Positive means displaced outboard.
for l,r in [(0,0),(.05,.05),(-.05,-.05),(-.05,.05),(.05,-.05)]:
 L=-.10-l;R=.10+r
 print('outboard offsets, shaft play, minimum drive overlap',l,r,round(R-L,4),round(5.50-R+L,4))
 ends=move(mir(end),-l)+move(end,r)
 rings=move(mir(br),-l)+move(br,r)
 check(ends,fixed+rings,'sleeves')
 check(rings,fixed,'bearing travel')
 for travel in [L,(L+R)/2,R]:
  shift=.325+travel
  shaftpos=move(shaft,travel)
  assert 5.726<11.7+l-6.1983905+shift<6.028
  coil=spring(-11.70-l,-6.1983905+shift)
  gearcup=move(hc,shift)
  gearpos=move(hub,shift)
  check(shaftpos,ends,'shaft ends')
  check(shaftpos,move(old,shift),'locator inside pocket')
  for a,b in [(shaftpos,gearpos),(shaftpos,gearcup),(shaftpos,coil),(coil,ends),(coil,gearcup),(gearpos,gearcup),(gearcup,move(old,shift))]:
   check(a,b,'stack')
  check(gearpos+gearcup+coil+shaftpos,fixed,'fixed clearance')
print('Outward-seated 0.30 travel. Spring length 5.727 to 6.027.')
for a,b,r in [(-12.3,-11.6,3.065),(-11.6,-7.1,3),(-7.1,-6.1,4.05),(-6.1,3.2,6.3),(3.2,11.6,2.32),(11.6,12.25,3.065),(12.25,13,3.45),(13,32.90,2.95)]:
 check(rod(a,b,r),fixed,'rotating envelope')
for a,b,r in [(0,6.85,6.3),(6.85,12.2,4.05),(12.2,13,3.45),(12.9,16,5),(16,32.90,2.95)]:
 gap=min(distance(p,a,b,s,d) for s in [-1,1] for d in [False,True])-r
 assert gap>.3
 print('Shell interval',a,b,'drop / installed lower bound',round(gap,4))
d=get('V102-compound-7T').translate((0,-4.80161,0))
# Include +/-0.05 pocket displacement and +/-0.125 screw tip play.
for y in [.05,.175,.25,.325,.4,.475,.60]:
 gaps=[]
 for a in np.arange(0,360/7,.5):
  pin=d.rotate((a,0,0)).translate((0,4.80161,0))
  crown=move(hub.rotate((0,-a/2,0)),y)
  g=pin.min_gap(crown,1)
  assert g>0,(a,y)
  gaps.append(g)
  if a%2==0:
   for phi in [-6,6]:assert (pin^crown.rotate((0,phi,0))).volume()>1e-7
 print('gear offset, poses, min and max running gap',y,len(gaps),round(min(gaps),5),round(max(gaps),5))

# V175 wheel sweep including a sleeve pushed inward to the shaft bottom.
q=np.frombuffer(buf,np.uint8,offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3,3)
q=q[(q[:,:,0].max(1)>50)&(q[:,:,0].min(1)<84)].astype(float)-[66.88,0,10.125]
for side in [-1,1]:
 margin=distance(q,32.75,47.77,side)-15.125
 print('V175 wheel envelope',side,round(margin,3))
 assert margin>1
check(pair(rod(32.75,47.77,15.125)),fixed,'wheels')
check(pair(rod(12.05,13,3.45)),fixed,'inward shoulder')
check(pair(rod(11.45,12.45,3.065)),fixed,'nose')
check(pair(rod(16,32.90,2.95)),fixed,'barrel')
check(rod(-7.1,-6,4.05),get('V102-compound-7T'),'V105')
check(rod(-11.75,-6.15,3),get('V102-compound-7T'),'spring')
check(rod(3.1,11.75,2.31),get('V102-compound-7T'),'hex')
for x in [-.15,0,.15]:
 for err in [-.124,0,.124]:
  check(move(shaft,x),move(old,x+.325+err),'locator')
print('Screw pocket and outer hardware clear. Spring force, coil bind and printed sliding fit untested.')

# V175 transformation of the rear rim, preserving its outer bowl.
raw=np.load(trial/'data'/'Rim-PETGrear1.npz')
v=raw['v'].copy()
z=v[:,1]-31
v[:,1]+=2-np.where(z>11,2,np.clip((z-1.85)/12.30,0,1)*2)
rim=M(m.Mesh64(v,raw['f'].astype('uint64')))
assert rim.status()==m.Error.NoError
check(end,rim,'rim')
print('V175 inner face and sleeve stand-off',rim.bounding_box()[1],rim.bounding_box()[1]-32.85)

check(end,rod(12.95,44,5)-rod(12.9,45,3),'bearing installation')
for side in [-1,1]:
 for y in [30.35,30.65,32.85]:
  print('shell to round extension',side,y,distance(p,y,y+.05,side,True)-2.95)
print('Wheel hex free span 2.40 -> 0.15. Locator movement +0.050. Physical testing pending.')

for y in [.65,.7]:
 vmax=max((d.rotate((a,0,0)).translate((0,4.80161,0))^hub.rotate((0,-a/2,0)).translate((0,y,0))).volume() for a in np.arange(0,360/7,1))
 print('Larger shift trial: extreme gear position, peak tooth overlap mm3',y,vmax)
