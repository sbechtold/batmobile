from shell import *
from scipy.spatial import cKDTree
a,b=[t.load(O/(n+'-shell.stl')) for n in ['V115','V116']]
def delta(a,b):
 r=a.vertices[cKDTree(b.vertices).query(a.vertices)[0]>0]
 dd=t.proximity.closest_point(b,r)[1]
 r=r[dd>.0001]
 print('Changed surface vertices',len(r),r.min(0),r.max(0),flush=True)
 for x,y in [(-95,23),(91,23),(21,21)]:
  assert not np.any(((r[:,0]-x)**2+(abs(r[:,1])-y)**2<3**2)&(r[:,2]<10))
 return r
p=delta(a,b);q=delta(b,a)
np.savez('/tmp/changes116',before=p,after=q)
print('Areas',a.area,b.area,flush=True)
for o in [a,b]:
 x,y,z=o.triangles_center.T;n=-o.face_normals[:,2]
 for m in [(x>=46)&(x<83.5)&(abs(y)<26.5)&(z>3.51)&(z<38),(x>16.89)&(x<25.11)&(abs(y)<27)&(z>10)&(z<37)]:
  print('projected down mm2 at 32,45',*[round((o.area_faces*n)[m&(n>np.cos(np.deg2rad(i)))].sum(),2) for i in (32,45)])
assert b.is_volume and b.body_count==1 and np.all(a.bounds==b.bounds)
s=M(b);old=M(a)
print('add, remove mm3',(s-old).volume(),(old-s).volume(),flush=True)
for name in ['chassis','hatch','box']:
 m=M(t.load(O/('V113-'+name+'.stl')))
 if name=='box':m=m.translate((-28.25,0,-27.9)).rotate((180,0,0)).translate((0,0,-5))
 print(name,(m^s).volume(),flush=True)
for f in sorted(O.glob('*.mesh')):
 if f.stem.startswith(('M2-body','strap-battery','M2-bat')):continue
 m=M(t.load(f,file_type='stl')).translate(((-2.1 if f.stem in ('riser','switch-envelope','switch-slider') else 0),0,-5))
 v=(s^m).volume()
 assert abs(v)<.0001,(f,v)
print('Installed mechanical envelopes clear')
