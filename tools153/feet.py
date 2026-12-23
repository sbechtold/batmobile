from records import *
import trimesh as t,manifold3d as md,hashlib,sys
M=md.Manifold
def solid(m):
 o=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
from build import step,struct
def tool(front):
 if front:
  X=np.linspace(-92.53,-87.21,46)
  Z=[-.22,.048,.105,.18,.29,.43,.65,.85,1.06,1.35]
  Y=[40.02,40.41,40.48,40.545,40.625,40.72,40.86,40.975,41.065,41.25]
 else:
  X=np.linspace(-57.02,-52.37,39)
  Z=[-.13,.05,.12,.21,.32,.44,.58,.71,.93]
  Y=[41.87,42.105,42.19,42.287,42.39,42.485,42.57,42.62,42.72]
 v=[]
 for x in X:
  if front:
   u=(x+89.7)*.034+.98*step((-x-90.07)/2.38)
   q=max(0,x+87.932)
  else:
   u=.81*step((x+54.41)/1.89)
   q=max(0,-56.308-x)
  u-=.45-np.sqrt(max(0,.45**2-min(.45,q)**2))
  v.extend([[x,yy+u,z] for z,yy in zip(Z,Y)]+[[x,46,Z[-1]],[x,46,Z[0]]])
 n=len(Z)+2;k=n*(len(X)-1)
 i=np.arange(k);j=i+1-(i%n==n-1)*n
 a=np.arange(1,n-1)
 f=np.vstack([np.c_[i,j,i+n],np.c_[j,j+n,i+n],np.c_[a*0,a+1,a],np.c_[a*0+k,a+k,a+k+1]])
 m=t.Trimesh(v,f,process=False)
 if m.volume<0:m.invert()
 assert m.is_volume
 return solid(m)
o=solid(t.load('out/arch153.stl'))-(tool(True)+tool(False))
g=o.to_mesh64()
p=t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False)
a=records('out/V152-shell.stl')
b=np.frombuffer(p.export(file_type='stl'),dtype='u1',offset=84).reshape(-1,50)
_,i,j=np.intersect1d(key(a),key(b),assume_unique=True,return_indices=True)
v=pts(b[np.setdiff1d(np.arange(len(b)),j)])
v=v[v[:,0,1]>0]
v=v[np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>0]
lost=pts(a[np.setdiff1d(np.arange(len(a)),i)])
lost=lost[lost[:,0,1]>0]
w=lost[:,[0,2,1]].copy();w[:,:,1]*=-1
def keys(q):
 r=np.zeros((len(q),50),dtype='u1');r[:,12:48]=q.reshape(-1,9).view('u1')
 return key(r)
keep=~np.isin(key(a),np.r_[keys(lost),keys(w)])
assert keep.sum()==len(a)-len(lost)*2
m=np.concatenate([v,v[:,[0,2,1]]*[1,-1,1]])
patch=t.Trimesh(m.reshape(-1,3),np.arange(m.size//3).reshape(-1,3),process=False)
Path('out/V153-shell.stl').write_bytes(bytes(80)+struct.pack('<I',keep.sum()+len(m))+a[keep].tobytes()+patch.export(file_type='stl')[84:])
print('retained',keep.sum(),'new per side',len(v),'bounds',lost.min((0,1)),lost.max((0,1)))
