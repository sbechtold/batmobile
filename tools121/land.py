import numpy as np,trimesh as t
for name,r in [('front',13),('rear',15.125)]:
 for path in ['out120/V120-'+name+'-snap.stl','out121/V121-'+name+'-snap.stl']:
  a=t.load(path)
  land=a.area_faces[(np.linalg.norm(a.triangles[:,:,:2],axis=2).min(axis=1)>r-.005)].sum()
  print(path,'outer tread land mm2',round(land,1))
