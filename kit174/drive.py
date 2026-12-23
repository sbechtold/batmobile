from pathlib import Path
import numpy as np,manifold3d as md,trimesh as t
def load(q):
 m=t.Trimesh(q.reshape(-1,3),np.arange(q.size//3).reshape(-1,3),process=False)
 m.merge_vertices()
 assert m.is_volume
 return md.Manifold(md.Mesh64(m.vertices,m.faces.astype('uint64')))
d=np.load('out/assembly174.npz')
a=load(d['V102-compound-7T']);b=load(d['V106-axle-14T'])
def rot(o,c,axis,ang):
 return o.translate(-np.array(c)).rotate(np.array(axis)*ang).translate(c)
for sign in [-1]:
 for delta in [0,-.2,.2]:
  volumes=[]
  for i in range(1440):
   x=rot(a,[0,4.8,15.125],[1,0,0],.5*i)
   y=rot(b,[66.88,0,15.125],[0,1,0],sign*.25*i).translate([0,delta,0])
   volumes.append(abs((x^y).volume()))
   if volumes[-1]>.001:break
  print('rotation sign',sign,'travel',delta,'samples',len(volumes),'max',max(volumes),flush=True)
  assert max(volumes)<.001
