from records import *
import trimesh as t,manifold3d as md,struct,vtk
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
import shapely as sh
M=md.Manifold
def solid(m):
 s=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype='uint64')))
 assert s.status()==md.Error.NoError,s.status()
 return s
def save(s,name):
 assert s.status()==md.Error.NoError,s.status()
 a=s.to_mesh64()
 m=t.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
 print(name,len(m.faces),m.is_volume,m.area_faces.min(),flush=True)
 m.export('out/'+name+'.stl')
def pair(a):return a+a.mirror((0,1,0))
def cyl(x,y,z,h,r):return M.cylinder(h,r,quality=112).translate((x,y,z))
def post(z,h,r):return cyl(-82.5,7.25,z,h,r)
def tool():
 # Profile evolves from the broad foot to a narrow return beside the hood.
 h=np.linspace(-1,25,261)[:,None]
 def c(a):return CubicSpline([-1,0,3,6,10,14,18,21,23,25],a)(h)
 inner=c([5.8,6.5,8.8,10.6,12.55,13.85,14.26,14.18,14,13.8])
 outer=c([19.3,19.24,19.05,18.95,18.85,18.7,18.62,18.45,18.15,18])
 depth=c([89.35,89.45,89.83,90.35,91.09,91.83,92.64,93.62,94.95,97.4])
 a=np.linspace(-np.pi/2,np.pi/2,141)[None,:]
 y=inner+(outer-inner)*(.5+.5*np.sin(a))
 x=-104.8+(104.8-depth)*np.cos(a)
 # Close the front of the cutter away from the headlamp.
 xx=np.linspace(0,1,25)[1:][None,:]; taper=xx**2*(3-2*xx)
 x=np.c_[h*0-109.7+4.9*(1-xx[:,::-1]),x,h*0-104.8-4.9*xx]
 y=np.c_[inner+(11.5-inner)*taper[:,::-1],y,outer+(16.2-outer)*taper]
 p=np.stack([x,y,np.broadcast_to(h,y.shape)],-1)
 n,k=y.shape
 v=p.reshape(-1,3)
 i=np.arange((n-1)*k);j=i+1-(i%k==k-1)*k
 l=np.arange(1,k-1)
 f=np.vstack([np.c_[i,j,j+k],np.c_[i,j+k,i+k],np.c_[l*0,l+1,l],np.c_[l*0,l,l+1]+(n-1)*k])
 return solid(t.Trimesh(v,f,process=False))
if __name__=='__main__':
 old=solid(t.load('out/V124-chassis.stl'))
 ch=old-M.cube((33.7,70,6)).translate((-120,-35,-1))
 save(ch-pair(post(-1,6,1.15)+post(-1,3.1,2.15)),'V160-chassis')
 if "--plate" in __import__("sys").argv:quit()
 # Close the old wing pockets and stepped bores before carving both channels.
 poly=sh.Polygon([(-87,0),(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-86,0)]).buffer(.46).intersection(sh.box(-102,-1,-86.59,30))
 fill=md.CrossSection([np.array(sh.orient_polygons(poly).exterior.coords[:-1])]).extrude(3.9).translate((0,0,.04))
 plug=cyl(-95,23,3.3,6.2,1.85)
 holes=post(3,3.95,1.63)+post(3,6.18,1.195)
 posts=post(3.5,22.55,3.6)-holes
 add=fill+fill.mirror((0,1,0))+pair(plug+posts)
 cuts=pair(tool())
 print('cut and fill',cuts.volume(),add.volume(),flush=True)
 shell=solid(t.load('out/V159-shell.stl'))
 save((shell+add)-cuts,'rough160')
