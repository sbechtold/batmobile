from light import *
from scipy.spatial import cKDTree
a=t.load(O/'V108-shell.stl');b=t.load(O/'V107-shell.stl')
assert a.is_volume and a.body_count==1 and np.array_equal(a.bounds,b.bounds)
tree=cKDTree(a.vertices)
def compare(q):
 d=tree.query(q)[0]
 q=q[d>0]
 if not len(q):return 0
 return t.proximity.closest_point(a,q)[1].max()
print('Mirror residual mm',compare(a.vertices*[1,-1,1]),flush=True)
q=b.vertices
r=q[tree.query(q)[0]>0]
d=t.proximity.closest_point(a,r)[1]
r=r[d>.0001]
print('Changed V107 vertex bounds',len(r),r.min(0),r.max(0))
x,y,z=r.T
assert z.min()>=3.49 and x.min()>=-85.01 and x.max()<=81.01
for X,Y in [(-95,23),(21,21),(91,23)]:
 for sign in [-1,1]:
  assert ((x-X)**2+(y-sign*Y)**2+(z-6)**2).min()>3.4**2
print('All six seat vertex regions retained')
s=M(a)
for n in ['chassis','hatch']:
 c=M(t.load(O/('V107-'+n+'.stl')))
 print(n,'intersection mm3',(s^c).volume())
print('Old/new solid volumes cc',b.volume/1000,a.volume/1000)
print('Changed vertices at shoulder reference locations')
for x0 in range(-85,81,10):
 v=r[(x>=x0)&(x<x0+10)]
 if len(v):print(x0,abs(v[:,1]).max().round(2),v[:,2].max().round(2))
