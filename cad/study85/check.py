import bpy,numpy as np,bmesh
from pathlib import Path
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
dg=bpy.context.evaluated_depsgraph_get()
s=bpy.data.objects['Circle_Circle.002']
with bpy.data.libraries.load(str(Path('build/m84/Batmobile-V84-study.blend').resolve())) as (src,dst):
 dst.objects=[s.name]
old=dst.objects[0]
def xyz(data):return np.array([p.co[:] for p in data])
V=xyz(s.data.vertices)
B=xyz(old.data.vertices)
fixed=(B[:,0]<=87)|(B[:,1]<=28)|(B[:,2]<=27)
assert np.array_equal(V[fixed],B[fixed])
print("CHECK unchanged outside rear mask",fixed.sum(),"of",len(V))
m=s.evaluated_get(dg).data
v=xyz(m.vertices)
assert {tuple(p) for p in v}=={tuple(p) for p in v*[1,-1,1]}
print('CHECK mirrored vertices',len(v))
def borders(o):
 b=bmesh.new();b.from_mesh(o.data)
 return sum(not e.is_manifold for e in b.edges)
print('CHECK raw boundary/nonmanifold edge counts',borders(old),borders(s))
assert borders(old)==borders(s)
m.calc_loop_triangles()
f=np.array([p.vertices[:] for p in m.loop_triangles])
x,y,z=v.T
zone=(x>62)&(abs(y)>20)&(z>16)
f=f[np.all(zone[f],axis=1)]
t=BVHTree.FromPolygons(v,f,all_triangles=True)
hits=[(a,b) for a,b in t.overlap(t) if a<b and set(f[a]).isdisjoint(f[b])]
print('CHECK local intersections',len(hits))
for a,b in hits[:8]:print(v[f[a]],v[f[b]])
assert not hits
# Test the edited fin surfaces directly against the wheels.
for name in ('tire','tire.001'):
 wheel=bpy.data.objects[name]
 print("CHECK upper rear region contacts with",name,len(t.overlap(BVHTree.FromObject(wheel,dg))))
# Find the four successive peaks in the trailing silhouette.
from scipy.signal import find_peaks
Z=np.arange(25,55.8,.15)
profile=np.array([v[(abs(z-h)<.23)&(y>32),0].max(initial=0) for h in Z])
peaks=find_peaks(profile,distance=31,prominence=.6)[0]
print("CHECK trailing peaks XZ",np.c_[profile[peaks],Z[peaks]].round(2).tolist())
assert len(peaks)==4 and np.all(np.diff(profile[peaks])>0)
def span(p):
 q=p[(p[:,1]>31)&(p[:,2]>28)&(p[:,2]<34)]
 return np.ptp(q[q[:,0]>q[:,0].max()-.4,1])
print('CHECK lower point projected Y span over last 0.4 mm V84 V85',span(B),span(V))
assert span(V)<1.4
for label,p in [('V84',B),('V85',V)]:
 h=[p[(abs(p[:,0]-i)<.34)&(p[:,1]>38),2].max() for i in range(103,114)]
 print('CHECK crown Z at X 103 through 113',label,np.round(h,2).tolist())
assert np.ptp(h[:7])<.15 and h[7]-h[10]>1.8
r=np.load('build/m85/trace.npz')
q,d=r['q'],r['d']
edges=np.array([e.vertices[:] for e in s.data.edges])
assert np.array_equal(B[:,[0,2]],V[:,[0,2]])
for j,(h,c,k) in enumerate(r['arcs']):
 i,t=edges.T
 sel=((q[i]-j)*(q[t]-j)<0)&(d[i]>0)&(d[t]>0)&(r['x'][i]>77+2*j)&(r['x'][t]>77+2*j)
 i,t=i[sel],t[sel]
 frac=((j-q[i])/(q[t]-q[i]))[:,None]
 for label,p in [('V84',B),('V85',V)]:
  P=p[i]+frac*(p[t]-p[i])
  xx=P[:,0]
  err=np.abs(P[:,2]-(h-k*(xx-c)**2))
  if label=="V84":before=err.mean()
  else:assert err.mean()<=before+.0001 and err.mean()<.1
  print('CHECK',label,'ridge',j,'samples',len(i),'range',xx.min(),xx.max(),'mean/max deviation',err.mean(),err.max(),P[err.argmax()])
  # Plot just the measured edge crossings. The camera is orthographic.
  order=np.argsort(xx)
  drop=P[:,1].max()-P[order[-1],1]
  print("CHECK",label,"inward return mm",j,round(drop,3))
  if label=="V84":original=drop
  else:assert drop<original
  xy=np.c_[825+(xx-87)*1650/69,490-(P[:,2]-39)*1650/69]
  with open('build/m85/'+label+'.mvg','w' if j==0 else 'a') as stream:
   print('polyline',' '.join('%.2f,%.2f'%tuple(row) for row in xy[order]),file=stream)
