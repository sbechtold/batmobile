import numpy as np, vtk, manifold3d as m
from scipy.ndimage import gaussian_filter as blur, map_coordinates as sample
from vtk.util.numpy_support import vtk_to_numpy
def ramp(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def band(v,a,b,r):return ramp(np.minimum(v-a,b-v)/r)
def read(name):
 r=vtk.vtkSTLReader();r.SetFileName(name);r.Update()
 mesh=r.GetOutput()
 return vtk_to_numpy(mesh.GetPoints().GetData()).astype(float),vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3).copy()
def surface(a,x,y,x0,y0=0):
 return sample(a,[(x-x0)*5,(y-y0)*5],order=1,mode='nearest')
def deck(x,y):
 a=blur(np.load('deck.npy'),(2,2.4))
 t=(x-66)/19
 return (1-t)*surface(a,x*0+66,y,60)+t*surface(a,x*0+85,y,60)+.16*np.sin(np.pi*t)
def hood(x,y):
 a=blur(np.load('hood.npy'),(6.5,2))
 return surface(a,x,y,-92)+.075
if __name__=='__main__':
 p,f=read('../m89/Batmobile-V89-exterior-proof.stl')
 x,y,z=p.T
 for fun,lo,hi,wide in [(hood,-89,-77,16.7),(deck,66,85.7,17.25)]:
  ids=(x>lo)&(x<hi)&(y>=0)&(y<wide)&(z>18)
  h=fun(x[ids],y[ids])
  w=band(x[ids],lo,hi,2)*ramp((wide-y[ids])/1.8)*ramp((y[ids]+.1)/2)*ramp((z[ids]-h+5)/2)
  z[ids]+=.94*w*(h-z[ids])
 # Relax compressed deck triangles in the plane of the new vent field.
 from scipy.sparse import coo_matrix
 ids=np.flatnonzero((x>68)&(x<84)&(y>1)&(y<16)&(z>22))
 a,b=f.ravel(),np.roll(f,1,axis=1).ravel()
 adj=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(p),len(p))).tocsr()[ids]
 n=adj.sum(axis=1).A
 weight=.55*band(x[ids],68,84,1.4)*band(y[ids],1,16,1.2)
 for i in range(9):p[ids]+=weight[:,None]*((adj@p)/n-p[ids])
 # Fair the valley just behind the side grille, away from the wheel lip.
 a=np.load('shoulder.npy')
 gx,gz=np.indices(a.shape)/5+np.array([26,12])[:,None,None]
 bump=.78*np.exp(-((gz-23-.55*(gx-44))/2.15)**2-((gx-44)/7.4)**2)
 weight=ramp((a-43)/3)
 target=blur((a+bump)*weight,(8,7))/np.maximum(blur(weight,(8,7)),1e-9)
 d=(target-a)*ramp((a-44)/2.1)
 ids=(x>33)&(x<53)&(z>16)&(z<33)&(y>39)
 u,v=x[ids],z[ids]
 w=band(u,33,53,5)*band(v,16,33,5)*ramp((y[ids]-39)/6)*ramp((np.hypot(u-66.875,v-11.55)-20)/4)
 before=y[ids].copy()
 y[ids]+=w*np.clip(surface(d,u,v,26,12),-.15,.95)
 print('shoulder correction',np.max(y[ids]-before))
 solid=m.Manifold(m.Mesh64(p,f.astype('uint64')))
 print('input',solid.status(),solid.num_tri())
 half=solid.trim_by_plane((0,1,0),0)
 print('half',half.status(),half.num_tri())
 out=half.to_mesh64()
 np.savez('base.npz',p=out.vert_properties,f=out.tri_verts)
