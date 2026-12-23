from records import *
import hashlib,struct,triangle,trimesh as t,shapely as sh
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
src=Path('out/V156-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='9297b7773f91f87b996ab5153e79c7887be39f59ca49b38348dc0c0bb8f237d6'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
import vtk
R=CS(np.arange(-110,139,4),[4.65,4.57,4.51,4.5,4.51,4.56,4.66,4.80,4.96,5.24,5.58,5.99,6.54,7.18,7.86,8.34,8.46,8.25,7.945,7.63,7.39,7.20,7.05,6.92,6.81,6.73,6.66,6.62,6.60,6.60,6.63,6.67,6.74,6.82,6.93,7.06,7.19,7.34,7.51,7.70,7.91,8.15,8.43,8.77,9.17,9.63,10.17,10.78,11.41,12.07,12.77,13.56,14.47,15.51,16.63,17.71,18.81,20.03,21.34,22.52,23.67,25.22,26.7])
k=.46
def project(x,y,z):
 ang=np.arctan2(y-23,-106-x)
 return np.stack([ang*12,z+k*(np.hypot(x+106,y-23)-R(np.degrees(ang)))],-1)
def loops(p):
 v,f=np.unique(p.reshape(-1,3),axis=0,return_inverse=True)
 f=f.reshape(-1,3)
 e=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 _,ix,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
 e=e[ix[c==1]]
 d=dict(e);L=[]
 while d:
  l=[next(iter(d))]
  while l[-1] in d:l.append(d.pop(l[-1]))
  L.append(v[l[:-1]].astype(float))
 for b in sorted(L,key=len,reverse=True)[:6]:
  if len(b):print(len(b),b.min(0).round(2),b.max(0).round(2),sh.is_valid_reason(sh.Polygon(project(*b.T))) if len(b)>2 else '-')
 print(len(e),len(np.unique(e)),len(L))
 return sorted(L,key=len,reverse=True)
def run():
 a=records(src);p=pts(a)
 x,y,z=p.transpose(2,0,1)
 s,q=project(x,abs(y),z).transpose(2,0,1)
 d=np.degrees(s/12)
 mask=((x<-89.85)&(abs(y)>16.04)&(d> -103)&(d<134)&(q> -1.01)&(z<2.44+2.42*step((-d-31)/9))).all(1)
 L=loops(p[mask&(y[:,0]>0)])
 print(mask.sum(),(mask&(y[:,0]>0)).sum())
 assert len(L)==1
 e=L[0];E=project(*e.T);poly=sh.Polygon(E)
 assert poly.is_valid
 sh.prepare(poly)
 ss,vv=np.meshgrid(np.arange(-21.6,28.10,.063),np.r_[np.arange(-1.04,.9,.031),np.arange(.92,4.96,.063)])
 xy=np.c_[ss.ravel(),vv.ravel()]
 xy=xy[sh.contains_xy(poly,*xy.T)&(cKDTree(E).query(xy)[0]>.044)]
 s,u=xy.T
 t0=s/12;deg=np.degrees(t0)
 radius=R(deg)
 # Distance in the section plane increases on oblique approaches to the wall.
 scale=np.sqrt(1+(R(deg,1)*180/np.pi/radius)**2)
 scale=np.minimum(1.55,scale)
 flank=step((deg-82)/42)
 scale*=1-.26*flank
 # Tangent roll from the contact surface to the V156 brim.
 h=np.array([.014,.014,.018,.05,.112,.22,.355,.51,.68,.87,1.09,1.4,1.8,2.15,2.5,2.81,3.14,3.5,4,5,6])
 ofs=np.array([-4,-1.4,-1.013,-.849,-.704,-.554,-.432,-.326,-.238,-.169,-.106,-.049,0,.035,.069,.076,.076,.076,.076,.076,.076])
 curve=CS(h+k*ofs,ofs)
 # Invert the rolled section in the slanted working plane.
 g=u.copy()
 for _ in range(6):
  g-=(g+k*(scale-1)*curve(g)-u)/(1+k*(scale-1)*curve(g,1))
 delta=scale*curve(g)
 height=u-k*delta
 # Close the lip into the intake-facing wall with a rounded end in plan.
 inner=CS([-110,-90,-78,-70,-62,-58,-54,-50,-46,-42,-38,-34,-30,-26],
 [4.56,4.55,4.94,5.545,6.47,7.115,7.69,7.90,7.725,7.35,7.015,6.75,6.54,6.37])
 roll=CS([-110,-90,-78,-70,-62,-58,-54,-50,-46,-42,-38,-34,-30,-26],
 [4.62,4.64,5.,5.6,6.54,7.20,7.85,8.29,8.40,8.24,7.99,7.72,7.47,7.29])
 angle=np.clip(deg,-103,-26)
 for _ in range(6):
  lip=step((height-1.72)/1.20)
  back=step((height-2.86)/1.22)
  blend=step((-deg-31)/9)
  dr=(roll(angle)-radius)*lip*(1-back)+(inner(angle)-radius)*back
  r=radius+delta*(1-lip*blend)+dr*blend
  height=u-k*(r-radius)
 # Preserve exact input contours at the patch limits.
 dist=sh.distance(sh.points(xy),poly.boundary)
 weight=step((deg+101)/19)*step((133.1-deg)/5.9)*step((u+.96)/.41)*step(dist/.25)
 weight*=step((2.36+2.44*step((-deg-31)/9)-height)/.84)
 reader=vtk.vtkSTLReader();reader.SetFileName(str(src));reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 v=np.c_[-106-r*np.cos(t0),23+r*np.sin(t0),height]
 for i in np.flatnonzero(weight<1):
  vec=np.array([-np.cos(t0[i]),np.sin(t0[i]),-k])
  pp=vtk.vtkPoints()
  loc.IntersectWithLine(v[i]+vec*2,v[i]-vec*2,1e-7,pp,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert pp.GetNumberOfPoints(),(i,v[i])
  v[i]+= (np.array(pp.GetPoint(0))-v[i])*(1-weight[i])
 print('new bounds',v.min(0),v.max(0))
 v=np.vstack([e,v])
 # Leave space at the original long edges for the final connecting triangles.
 rad=.15
 b=v[:len(E)]
 outline=sh.Polygon(E)
 dist=sh.distance(sh.points(xy),outline.boundary)
 pts2=v[len(E):][dist>np.where(xy[:,1]>.1,rad,.08)]
 def planar(v):
  x,y,z=v.T
  radial=np.c_[x+106,y-23]
  return radial*(1+2.18*z[:,None]/np.linalg.norm(radial,axis=1)[:,None])
 uv=planar(np.vstack([b,pts2]))
 outline=sh.Polygon(uv[:len(E)])
 assert outline.is_valid
 sh.prepare(outline)
 keep2=sh.contains_xy(outline,*uv.T)
 keep2[:len(E)]=True
 v2=np.vstack([b,pts2])[keep2];idx=np.arange(len(E))
 g=triangle.triangulate(dict(vertices=uv[keep2],segments=np.c_[idx,np.roll(idx,1)]),'pQY')
 j=v2[g['triangles'][:,[0,2,1]]]
 f=np.vstack([j,j[:,[0,2,1]]*[1,-1,1]])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 data=bytes(80)+struct.pack('<I',(~mask).sum()+len(f))+a[~mask].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V157-shell.stl').write_bytes(data)
 print('unchanged',(~mask).sum(),'each side',len(j))
if __name__=='__main__':run()
