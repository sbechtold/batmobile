from records import *
import trimesh as t, struct, hashlib
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
src='out/V170-shell.stl'
N=1024
first=2750924
def section(v):
 x,y,z=v.T
 r=np.hypot(y,z-17.9)
 d=np.degrees(np.arctan2(abs(y),z-17.9))
 return r,d
def plan(v,rim):
 r,d=section(v)
 rd,angle=section(rim)
 tip=CubicSpline(angle,-rim[:,0],bc_type='clamped')
 radius=CubicSpline(angle,rd,bc_type='clamped')
 offset=CubicSpline([0,35,60,75,90,120,150,180],[2.35,2.13,1.68,1.49,1.55,1.90,2.10,2.15],bc_type='clamped')
 return (v[:,0]+tip(d)-offset(d))/np.hypot(1,np.degrees((tip(d,1)-offset(d,1))/r)),r-radius(d)
def split(tri,h,level):
 # Bisect crossing edges in a canonical order, independent of winding.
 lo=h<level
 sel=lo.any(1)&~lo.all(1)
 ids=np.flatnonzero(sel)
 if not len(ids):return tri,h
 j=(lo[ids]==(lo[ids].sum(1)==1)[:,None]).argmax(1)
 order=(j[:,None]+np.arange(3))%3
 a,b,c=tri[ids[:,None],order].transpose(1,0,2)
 u,v,w=h[ids[:,None],order].T
 def between(b,v):
  return ((v-level)[:,None]*a+(level-u)[:,None]*b)/(v-u)[:,None]
 p=between(b,v);q=between(c,w);l=np.full_like(v,level)
 def stack(a,b,c):return np.stack((a,b,c),1)
 return np.concatenate((tri[~sel],stack(a,p,q),stack(p,b,c),stack(p,c,q))),np.concatenate((h[~sel],stack(u,l,l),stack(l,v,w),stack(l,w,l)))
def build():
 assert hashlib.sha256(Path(src).read_bytes()).hexdigest()=='2f8b6eb9ed9696fa0c4faaa03a04a3089ad1ea7979e3985f6600824fe0853397'
 raw=records(src);p=pts(raw)
 rim=p[first+185*N:first+186*N,0].astype(float)
 # Recover the forward land by restoring just the axial groove displacement.
 ix=np.concatenate([first+(np.arange(185,207)[:,None]+k)*N+np.arange(N) for k in (0,255)]).ravel()
 band=p[ix].copy()
 ang=np.arctan2(band[:,:,1],band[:,:,2]-17.9)
 band[:,:,0]=rim[np.rint(ang*N/(2*np.pi)).astype(int)%N,0]
 print('Front fill maximum',abs(band-p[ix]).max())
 assert abs(band-p[ix]).max()<.276
 x,y,z=p.transpose(2,0,1)
 sub=np.flatnonzero(((x<-89)&(x>-111)&(abs(y)<20)&(np.hypot(y,z-17.9)>13)).any(1))
 v,inv=np.unique(p[sub].reshape(-1,3),axis=0,return_inverse=True)
 h,g=plan(v.astype(float),rim[:513])
 f=inv.reshape(-1,3)
 mask=(h[f].min(1)<.28)&(h[f].max(1)>-.28)&(g[f].mean(1)>-.25)
 # Only the continuous outer shell loop containing the crown.
 import scipy.sparse as sp
 a=f[mask];b=np.roll(a,1,1)
 _,labels=sp.csgraph.connected_components(sp.coo_matrix((np.ones(a.size),(a.ravel(),b.ravel())),shape=(len(v),len(v))),directed=False)
 lab=labels[a[:,0]]
 pick=lab[np.linalg.norm(v[a].mean(1)-[-91.99,0,32.8],axis=1).argmin()]
 sel=sub[mask][lab==pick];tri=p[sel].astype(float)
 val=h[a[lab==pick]]
 print('Rear patch',len(sel),tri.min((0,1)),tri.max((0,1)))
 assert not np.intersect1d(sel,ix).size
 for level in np.linspace(-.28,.28,17):
  close=abs(val-level)<.0005
  val[close]=level
  tri,val=split(tri,val,level)
 depth=.275*np.clip((.28-abs(val))/.21,0,1)
 s=depth/.275
 depth=.275*s*s*(3-2*s)
 r=np.hypot(tri[:,:,1],tri[:,:,2]-17.9)
 tri[:,:,1:]-=(tri[:,:,1:]-[0,17.9])*(depth/r)[:,:,None]
 F=np.concatenate([band,tri]).astype('f4')
 F=F[~np.any(np.all(F==np.roll(F,1,axis=1),axis=2),axis=1)]
 mesh=t.Trimesh(F.reshape(-1,3),np.arange(F.size//3).reshape(-1,3),process=False)
 keep=np.ones(len(p),bool);keep[ix]=False;keep[sel]=False
 assert keep[first:first+185*N].all() and keep[first+255*N:first+(255+185)*N].all()
 print('Unmodified face and inlet triangles',2*185*N,'minimum patch area',mesh.area_faces.min())
 Path('out/V171-shell.stl').write_bytes(bytes(80)+struct.pack('<I',keep.sum()+len(F))+raw[keep].tobytes()+mesh.export(file_type='stl')[84:])
if __name__=='__main__':build()
