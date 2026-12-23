from records import *
import shapely as sh,hashlib,struct
from collections import Counter
src=Path('out/V173-shell.stl')
dst=Path('out/V174-shell.stl')
def perimeter(q):
 edges=Counter((tuple(a),tuple(b))for face in q for a,b in zip(face,np.roll(face,1,0)))
 assert max(edges.values())==1
 return {(a,b) for a,b in edges if not edges[b,a]}
def signed(q):
 a,b,c=q.transpose(1,0,2)
 return ((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0])/2
def repair(q):
 edges=perimeter(q);adj=dict(edges)
 assert len(adj)==len(edges)==14
 ring=[min(adj)]
 while adj:ring.append(adj.pop(ring[-1]))
 poly=sh.Polygon(ring)
 assert poly.is_valid
 faces=[]
 for tri in sh.constrained_delaunay_triangles(poly).geoms:
  faces.append(np.array(sh.orient_polygons(tri,exterior_cw=True).exterior.coords)[:3])
 r=np.array(faces)
 assert len(r)==12 and perimeter(r)==edges and (signed(r)<0).all()
 assert abs(signed(q).sum()-signed(r).sum())<1e-10
 assert sh.union_all(sh.polygons(r)).equals(poly)
 print('Reversed before',sum(signed(q)>0),'after',sum(signed(r)>0),'footprint mm2',poly.area,'unchanged boundary edges',len(edges))
 return r
if __name__=='__main__':
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='dffc13524ec01ee113d20ea03a2d567b794abec666e7dd4e144e55b1a6ee7102'
 raw=records(src);p=pts(raw)
 x,y,z=p.transpose(2,0,1)
 keep=np.ones(len(p),bool);patch=[]
 for s in [-1,1]:
  sel=((x>-56.06)&(x<-55.42)&(s*y>41.7)&(s*y<42.05)&(z==0)).all(1)
  assert sel.sum()==16
  keep[sel]=False
  q=p[sel,:,:2].astype(float);q[:,:,1]*=s
  if s<0:q=q[:,::-1]
  r=repair(q)
  r[:,:,1]*=s
  if s<0:r=r[:,::-1]
  patch.append(r)
 assert np.array_equal(patch[0][:,::-1]*[1,-1],patch[1])
 f=np.pad(np.vstack(patch),((0,0),(0,0),(0,1))).astype('<f4')
 new=np.zeros((len(f),50),'u1')
 new[:,:12]=np.array([0.,0.,-1.],'<f4').view('u1')
 new[:,12:48]=f.reshape(-1,9).view('u1')
 with dst.open('wb') as o:
  o.write(src.open('rb').read(80)+struct.pack('<I',keep.sum()+len(f)))
  o.write(raw[keep].tobytes());o.write(new.tobytes())
 out=records(dst)
 assert np.array_equal(out[:-24],raw[keep])
 bed=pts(out);bed=bed[(bed[:,:,2]==0).all(1)]
 assert (signed(bed[:,:,:2].astype(float))<0).all()
 print('Byte-identical retained triangles',keep.sum(),'including every triangle off bed. Replaced 32 with 24. Reversed bed triangles 0.')
