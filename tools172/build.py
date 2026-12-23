from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t,struct
src='out/V171-shell.stl'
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
N=1024
def profile(d):
 A=tip(d)+.76-.57*step((d-35)/70)-.14*step((d-140)/40)
 R=ring(d,[14.46,14.62,14.92,15.38,15.69,15.88,16.,16.07,16.10,16.15,16.18,16.18,16.22,16.36,16.59,16.77,16.86,16.90])-.28
 return A,R
def distance(d):
 return CS([0,25,45,60,70,80,90,105,130,150,180],[6.6,6.0,5.0,4.1,3.15,2.98,3.2,4.05,4.65,5,5.15],bc_type='clamped')(d)
def cut(p):
 x,y,z=p.transpose(2,0,1)
 ids=np.where(((x<-85)&(abs(y)<21)&(z<36)&(np.hypot(y,z-17.9)>13)).any(1))[0]
 v,idx=np.unique(p[ids].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float);f=idx.reshape(-1,3)
 a,r,phi=polar(v);d=np.degrees(abs(phi))
 A,R=profile(d)
 value=a-A+distance(d)-1.4*np.maximum(abs(v[:,1])-16.85,0)*step((d-55)/14)
 # Select the frontmost connected band, stopping on the original land.
 mask=(value[f].max(1)>0)&((r-R)[f].min(1)>-.0001)
 from scipy.sparse import coo_matrix,csgraph
 g=f[mask]
 e=g.copy();e[value[e]<=0]=np.broadcast_to(g[np.arange(len(g)),value[g].argmax(1),None],g.shape)[value[e]<=0]
 _,lab=csgraph.connected_components(coo_matrix((np.ones(g.size),(e.ravel(),np.roll(e,1,1).ravel())),shape=(len(v),len(v))),directed=False)
 sel=lab[e[:,0]]==lab[np.argmin(np.linalg.norm(v-[-94.34,0,32.08],axis=1))]
 loss=ids[mask][sel]
 g=g[sel];print(len(g),v[g].min((0,1)),v[g].max((0,1)))
 f=g[(value[g].min(1)<=0)]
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
def loft(edge,outer):
 t=np.arange(N)*2*np.pi/N
 d=np.degrees(np.arccos(np.cos(t)))
 A,R=profile(d)
 start=xyz(A,R,t)
 error,idx=cKDTree(edge).query(start)
 assert error.max()<.00002
 rows=[edge[idx]]
 a1,r1=resample(outer,t)
 D=A-a1
 # Rolled edge with the same section at every azimuth.
 for u in np.linspace(.02,.1,5):rows.append(xyz(A,R+u,t))
 for theta in np.linspace(0,np.pi/2,33)[1:]:
  rows.append(xyz(A-.46*(1-np.cos(theta)),R+.1+.46*np.sin(theta),t))
 S=CS([0,25,45,60,72,80,90,105,130,150,180],[4.65,4.24,3.54,2.78,2.17,2.21,2.39,2.92,3.38,3.65,3.78],bc_type='clamped')(d)
 # Symmetric profile measured behind the roll. Keep the outer join fixed.
 rs=CS([0,10,20,30,40,50,60,68,74,80,90,100,110,120,130,140,150,160,170,180],[14.94,15.02,15.31,15.80,16.46,17.28,17.96,17.71,17.12,16.78,16.62,16.76,16.84,16.81,16.84,16.96,17.48,18.12,18.04,17.83],bc_type='clamped')(d)
 from scipy.ndimage import gaussian_filter1d as gf
 def smooth(v):return gf((v+np.roll(v[::-1],1))/2,9,mode='wrap')
 print('seam to boundary',min(D-S),'seam offsets',S[::256])
 base=R+.56
 delta=rs-base
 slope=.7*delta/(S-.46)*(1-step((d-155)/11))
 rear=smooth(r1)+(r1-smooth(r1))*step((d-158)/8)
 weight=step((d-155)/10)
 # Scale the groove section by the longitudinal sweep of the seam.
 width=np.hypot(1,np.gradient(np.r_[A[-1]-S[-1],A-S,A[0]-S[0]])[1:-1]*N/(2*np.pi*rs))
 def section(x):
  u=np.clip((x-.46)/(S-.46),0,1)
  q=np.clip((x-S)/(D-S),0,1)
  r=base+delta*(2.30*u*u-1.30*u**3)
  r+=slope*(D-S)*q*(1-q)**2+(rear-rs)*q*q*(2-q+weight*(1-q))+(r1-rear)*q**4
  groove=.275*step((.28-np.abs(x-S)/width)/.21)
  return xyz(A-x,r-groove,t)
 assert np.min(D-S-.28*width)>.03
 for u in np.linspace(0,1,76)[1:]:rows.append(section(.46+u*(S-.28*width-.46)))
 for u in np.linspace(-.28,.28,25)[1:]:rows.append(section(S+u*width))
 for u in np.linspace(0,.965,34)[1:]:rows.append(section(S+.28*width+u*(D-S-.28*width)))
 rows=np.array(rows);other=np.roll(rows,-1,axis=1)
 print("bottom Z",rows[:,:,2].min());assert rows[:,:,2].min()>0
 F=np.concatenate([np.stack([rows[:-1],other[:-1],rows[1:]],2).reshape(-1,3,3),np.stack([other[:-1],other[1:],rows[1:]],2).reshape(-1,3,3),strip(rows[-1],outer)])
 return F[:,[0,2,1]]
if __name__=='__main__':
 raw=records(src);p=pts(raw)
 loss,fringe,loops=cut(p)
 assert len(loops)==1
 F=loft(p[loss].reshape(-1,3),loops[0])
 f=np.vstack([F,fringe])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 keep=np.ones(len(p),bool);keep[loss]=False
 Path('out/V172-shell.stl').write_bytes(bytes(80)+struct.pack('<I',keep.sum()+len(f))+raw[keep].tobytes()+seg.export(file_type='stl')[84:])
