from pathlib import Path
import numpy as np,trimesh as t,manifold3d as md,itertools
kit=next(Path('kit123').glob('*Kit'))
def solid(m):
 assert m.is_volume, (m.bounds,m.is_watertight)
 s=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64')))
 assert s.status()==md.Error.NoError
 return s
def arraymesh(p):
 m=t.Trimesh(p.reshape(-1,3),np.arange(p.size//3).reshape(-1,3),process=False)
 m.merge_vertices(digits_vertex=7)
 return solid(m)
def collision(a,b):
 aa=np.array(a.bounding_box());bb=np.array(b.bounding_box())
 if np.any(aa[:3]>=bb[3:]-1e-5) or np.any(bb[:3]>=aa[3:]-1e-5):return 0
 q=a^b
 assert q.status()==md.Error.NoError
 return abs(q.volume())
def box(a,b):
 return md.Manifold.cube(np.subtract(b,a)).translate(a)
items={}
for name,p in np.load('out/assembly174.npz').items():
 try:items[name]=arraymesh(p)
 except Exception as e:print('error',name,e)
print('Assembly objects',len(items))
items['chassis']=solid(t.load('out/V160-chassis.stl')).translate((0,0,5))
for a,b in itertools.combinations(items,2):
 v=collision(items[a],items[b])
 if v>.0001:print('Contact',a,b,round(v,5))
print('Parts checked')
shell=solid(t.load('out/V174-shell.stl')).translate((0,0,5))
print('Shell loaded')
for name,o in items.items():
 v=collision(shell,o)
 if v>.0001:print('SHELL HIT',name,v)
print('shell complete')
for name,o in list(items.items())+[('shell',shell)]:
 if name in ['V123-hatch','battery','model113-Snap','model113-Black','model113-Red','model113-Yellow'] or name.startswith('M2-hatch'):continue
 v=collision(box([-53.75,-13,-20],[-2.75,13,25.5]),o)
 if v>.0001:print('Battery sweep',name,v)
 for dz in [.1,1,2,3,4,6]:
  if collision(items['V123-hatch'].translate((0,0,-dz)),o)>.0001:print('Hatch travel',name,dz)
print('Battery and hatch complete')
