from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t,struct
src='out/V169-shell.stl'
def step(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def ring(deg,values):
 return CS([0,15,30,45,55,65,75,85,90,100,110,120,130,140,150,160,170,180],values,bc_type='clamped')(deg)
def tip(d):
 return ring(d,[93.58,93.73,94.10,94.69,95.21,95.83,96.55,97.43,97.96,99.24,100.78,102.5,104.36,106.3,108.12,109.47,110.29,110.63])
def polar(p):
 x,y,z=p.T
 return -x,np.hypot(y,z-17.9),np.arctan2(y,z-17.9)
def field(v):
 a,r,phi=polar(v);d=np.degrees(abs(phi))
 A=tip(d)
 # The front band runs between the seat and the outer return.
 k=ring(d,[3.38,3.38,3.3,3.12,2.8,2.55,2.45,2.43,2.5,2.8,3.1,3.4,3.45,3.55,3.4,3,2.5,2.5])
 g=a-A+k-.86*(r-16)
 q=step((d-108)/52)
 g=np.minimum(g,17.49-r+.075*(a-A)+2.4*(1-q))
 g=np.minimum(g,17.08-abs(v[:,1]))
 return np.minimum.reduce([np.maximum(g,14.12-r),a-92.19+3.0*step((r-13)/1.65),r-11.36])
def cut(p):
 x,y,z=p.transpose(2,0,1)
 ids=np.where(((x<-88.9)&(abs(y)<19)&(z<36)).any(1))[0]
 v,idx=np.unique(p[ids].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float);f=idx.reshape(-1,3);value=field(v)
 hit=value[f]>0;m=hit.any(1)
 loss=ids[m];f=f[m&~hit.all(1)]
 lines=[];fringe=[]
 for face in f:
  poly=[];cutline=[]
  for i,j in zip(face,np.roll(face,-1)):
   if value[i]<=0:poly.append(v[i])
   if (value[i]>0)!=(value[j]>0):
    a,b=sorted((i,j))
    pt=v[a]+(v[b]-v[a])*np.clip(value[a]/(value[a]-value[b]),.002,.998)
    poly.append(pt);cutline.append((a,b,pt))
  lines.append(cutline)
  for j in range(2,len(poly)):fringe.append([poly[0],poly[j-1],poly[j]])
 from collections import defaultdict
 adj=defaultdict(list);coords={}
 for l in lines:
  (i,j,P),(k,m,Q)=l;adj[i,j].append((k,m));adj[k,m].append((i,j));coords[i,j]=P;coords[k,m]=Q
 assert all(len(e)==2 for e in adj.values())
 loops=[]
 while coords:
  start=next(iter(coords));key=start;arr=[]
  while key in coords:
   arr.append(coords.pop(key));key=next((i for i in adj[key] if i in coords),None)
  loops.append(np.array(arr))
 loops.sort(key=len,reverse=True)
 print('loops',len(loops))
 for l in loops[:10]:
  a,r,phi=polar(l);d=np.diff(np.unwrap(np.r_[phi,phi[0]]));print(len(l),l.min(0),l.max(0),r.min(),r.max(),d.sum(),min(d),max(d),sum(d*np.sign(d.sum())<0))
 return loss,np.array(fringe),loops
def xyz(a,r,t):
 return np.stack([-a,r*np.sin(t),17.9+r*np.cos(t)],-1)
def resample(loop,t):
 a,r,p=polar(loop)
 return np.array([np.interp(t,p,k,period=2*np.pi) for k in (a,r)])
def strip(loop,ringv):
 # Merge the two angular orders while preserving every original cut edge.
 def order(v):
  p=polar(v)[2];i=np.argsort(p);return np.r_[p[i],p[i[0]]+2*np.pi],np.vstack([v[i],v[i[0]]])
 a,v=order(loop);b,w=order(ringv)
 i=j=0;faces=[]
 while i<len(a)-1 or j<len(b)-1:
  if j==len(b)-1 or (i<len(a)-1 and a[i+1]+a[i]<b[j+1]+b[j]):
   faces.append([v[i],v[i+1],w[j]]);i+=1
  else:
   faces.append([v[i],w[j+1],w[j]]);j+=1
 return np.array(faces)
def loft(loops):
 outer,inner=loops
 N=1024
 t=np.arange(N)*(2*np.pi/N)
 deg=np.degrees(np.arccos(np.cos(t)))
 a0,r0=resample(inner,t);a1,r1=resample(outer,t)
 A=tip(deg)+.76-.57*step((deg-35)/70)-.14*step((deg-140)/40)
 # One smooth, uninterrupted joint, 0.56 mm across, around the rim.
 R=ring(deg,[14.46,14.62,14.92,15.38,15.69,15.88,16.,16.07,16.10,16.15,16.18,16.18,16.22,16.36,16.59,16.77,16.86,16.90])
 # Use a tangent slope into the inlet, then round into the seam land.
 end=R-.48
 aend=A-.085
 slope=.32+.11*step((deg-10)/90)
 # Smooth measured seat data away from the preserved turbine.
 from scipy.ndimage import gaussian_filter1d
 root=gaussian_filter1d(r0,10,mode='wrap')
 lean=ring(deg,[.48,.39,.20,.14,.14,.13,.13,.12,.12,.105,.085,.065,.045,.036,.032,.030,.027,.025])
 # The cheek is a ruled bevel with a tangent roll into the inner wall.
 width=ring(deg,[1.27,1.47,1.86,2.25,2.39,2.46,2.49,2.52,2.54,2.61,2.69,2.76,2.85,3.05,3.39,3.75,3.99,4.08])
 knee=end-width
 back=aend-slope*width-.24*width
 L=back-a0;H=knee-root
 lean=np.minimum(lean,.96*H/L)
 first=last=L/3
 tangent=2*H/L-lean
 rows=[]
 def bez(b,c,d,e,q):return (1-q)**3*b+3*q*(1-q)**2*c+3*q*q*(1-q)*d+q**3*e
 for q in np.linspace(.011,1,127):
  a=bez(a0,a0+first,back-last,back,q)
  r=bez(root,root+first*lean,knee-last*tangent,knee,q)+(r0-root)*(1-step(q/.26))
  rows.append(xyz(a,r,t))
 # Ease into the sloped face, then maintain one constant section.
 roll=.36*width
 for q in np.linspace(0,1,28)[1:]:
  a=bez(back,back+.40*roll,back+.65*slope*roll+.24*width,back+slope*roll+.24*width,q)
  r=bez(knee,knee+.40*roll*tangent,knee+.65*roll,knee+roll,q)
  rows.append(xyz(a,r,t))
 for q in np.linspace(.36,1,25)[1:]:
  rows.append(xyz(back+.24*width+slope*width*q,knee+width*q,t))
 for q in np.linspace(0,1,9)[1:]:
  rows.append(xyz(bez(aend,aend+.07*slope,A,A,q),end+.20*q,t))
 for off in np.linspace(-.28,.28,23)[1:]:
  depth=.275*step((.28-abs(off))/.192)
  rows.append(xyz(A-depth,R+off,t))
 # Roll the edge into the existing hood and lower return.
 start=R+.28
 da=A-a1;dr=r1-start
 print('minimum outer margins',da.min(),dr.min())
 for q in np.linspace(0,.966,49)[1:]:
  a=bez(A,A,a1+da*.51,a1,q)
  r=bez(start,start+dr*.69,r1-.014*da-.10*dr,r1,q)
  rows.append(xyz(a,r,t))
 rows=np.asarray(rows)
 other=np.roll(rows,-1,axis=1)
 F=np.concatenate([np.stack([rows[:-1],other[:-1],rows[1:]],2).reshape(-1,3,3),np.stack([other[:-1],other[1:],rows[1:]],2).reshape(-1,3,3),strip(inner,rows[0]),strip(rows[-1],outer)])
 # At top center, increasing theta is +Y. The outside normal faces -X.
 return F[:,[0,2,1]]
if __name__=='__main__':
 raw=records(src);p=pts(raw)
 loss,fringe,loops=cut(p)
 F=loft(loops)
 f=np.vstack([F,fringe])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 keep=np.ones(len(p),bool);keep[loss]=False
 Path('out/V170-shell.stl').write_bytes(bytes(80)+struct.pack('<I',keep.sum()+len(f))+raw[keep].tobytes()+seg.export(file_type='stl')[84:])
