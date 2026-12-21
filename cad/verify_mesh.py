from pathlib import Path
import numpy as np, json
p=Path('output')
dtype=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')])
r={}
for f in p.glob('batmobile-*.stl'):
 with f.open('rb') as s:
  s.seek(80); n=int.from_bytes(s.read(4),'little');a=np.fromfile(s,dtype,count=n)
 v=a['v'].astype(float); vv=np.round(v.reshape(-1,3),5)
 _,ix=np.unique(vv,axis=0,return_inverse=True);ix=ix.reshape(-1,3)
 ed=np.sort(np.concatenate([ix[:,[0,1]],ix[:,[1,2]],ix[:,[2,0]]]),axis=1)
 _,counts=np.unique(ed,axis=0,return_counts=True)
 area=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)/2
 r[f.name]={'triangles':n,'size_mm':(v.max((0,1))-v.min((0,1))).round(3).tolist(),'boundary_edges':int((counts==1).sum()),'nonmanifold_edges':int((counts>2).sum()),'degenerate_triangles':int((area<1e-10).sum())}
print(json.dumps(r,indent=2))
(p/'mesh-validation.json').write_text(json.dumps(r,indent=2))
