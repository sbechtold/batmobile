from records import *
import trimesh as t,manifold3d as md,hashlib,sys
M=md.Manifold
def solid(m):
 o=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
def save(o,path):
 g=o.to_mesh64()
 m=t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False)
 print(path,len(m.faces),m.area_faces.min(),flush=True)
 m.export(path)
def stay():
 layers=[]
 for r,w,d,x in [(5.08,1.52,1.52,-91.95),(5.65,1.46,1.48,-91.89),(6.18,1.09,1.37,-91.78),(8.57,1.04,1.37,-91.56),(9.35,1.28,1.75,-91.20),(10.24,1.34,1.91,-91.23),(11.57,1.65,1.56,-91.13),(12.89,1.65,1.56,-91.13)]:
  a=np.arange(24)*np.pi/12
  layers.append(np.c_[x+(d/2-.18)*np.sign(np.cos(a+np.pi/24))+.18*np.cos(a+np.pi/24),(w/2-.18)*np.sign(np.sin(a+np.pi/24))+.18*np.sin(a+np.pi/24),np.full(len(a),r)])
 f=[]
 for i in range(24):
  j=(i+1)%24
  for k in range(0,168,24):
   f.extend([[i+k,j+k,j+k+24],[i+k,j+k+24,i+k+24]])
  if 0<i<23:f.extend([[0,j,i],[168,168+i,168+j]])
 return solid(t.Trimesh(np.vstack(layers),f))
if __name__=='__main__':
 m=t.load('out/front154.stl')
 print('prior',m.is_volume,m.area_faces.min(),flush=True)
 b=solid(m);a=stay()
 for ang in [0,120,-120]:
  b+=a.rotate((ang,0,0)).translate((0,0,17.9))
 save(b,'out/V154-shell.stl')
