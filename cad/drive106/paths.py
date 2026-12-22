"""Measure crossings of the mid-height arc of each tooth in relative-extrusion G-code."""
import numpy as np,collections,math,re,sys
from build import rows
old=[(2.35,2.94,4.32),(2.59,2.99,5.10),(2.96,3.29,6.20),(4.25,3.45,5.94),(5.7,3.18,4.1)]
def paths(file):
 width=.42;active=False;pos=0j;z=0;d=collections.defaultdict(list)
 for l in open(file):
  if l.startswith('; LINE_WIDTH: '):width=float(l.split(': ')[1])
  if l.startswith('; Z_HEIGHT: '):z=float(l.split(': ')[1])
  if l.startswith('; start printing object'):active=l.strip().endswith(': 104')
  if l.startswith('; stop printing object'):active=False
  if not active or not l.startswith(('G1 ','G2 ','G3 ')):continue
  a={k:float(v) for k,v in re.findall(r'([XYIJE])(-?[.0-9]+)',l.split(';')[0])}
  q=complex(a.get('X',pos.real),a.get('Y',pos.imag))
  if a.get('E',0)>0 and q!=pos:
   if l[1]=='1':p=[pos,q]
   else:
    c=pos+complex(a['I'],a['J']);sign=1 if l[1]=='3' else -1
    arc=(sign*np.angle((q-c)/(pos-c)))%(2*np.pi)
    p=c+(pos-c)*np.exp(1j*sign*np.linspace(0,arc,1+max(2,math.ceil(abs(pos-c)*arc/.025))))
   d[z].extend((u,v,width) for u,v in zip(p[:-1],p[1:]))
  pos=q
 return d
def analyze(path,table):
 d=paths(path);stats=[];reach=[]
 for i in range(49,82):
  z=i/10
  root,tip=[np.interp(10.5-z+.05,[r[0] for r in table],[r[j] for r in table]) for j in (1,2)]
  a,b,w=np.array(d[z]).T
  a-=143+115j;b-=143+115j
  v=np.r_[a,b];width=np.tile(w.real,2)
  sect=np.rint(np.angle(v)*7/np.pi).astype(int)%14
  reach.extend(max((abs(v)+width/2)[sect==j])-tip for j in range(14))
  radius=(root+tip)/2
  mask=(abs(a)>radius)!=(abs(b)>radius)
  cross=(a[mask]+b[mask])/2
  ids=np.rint(np.angle(cross)*7/np.pi).astype(int)%14
  counts=np.bincount(ids,minlength=14)
  stats.append(counts)
 s=np.array(stats)
 print(path,'mid-tooth crossings',dict(collections.Counter(s.ravel().tolist())),'multi',np.sum(s>=2),'of',s.size)
 print('multi per layer, z=4.9 to 8.1',(s>=2).sum(axis=1).tolist())
 print('zero locations',np.argwhere(s==0).tolist()[:15])
 print('Estimated outer bead reach minus target tip radius, mm',np.round(np.percentile(reach,[0,50,100]),4))
 return s
if __name__=='__main__':
 analyze(sys.argv[1],old)
 assert analyze('test.gcode',rows).min()>0
