import bpy,numpy as np
from mathutils.bvhtree import BVHTree
def tree(n):
 return BVHTree.FromObject(bpy.data.objects[n],bpy.context.evaluated_depsgraph_get())
body=tree('Circle_Circle.002')
Z=np.arange(29,49,.25)
X=np.array([max(p.x for y in np.arange(33,46,.05) if (p:=body.ray_cast((125,y,z),(-1,0,0))[0])) for z in Z])
print('CHECK',bpy.path.basename(bpy.data.filepath),'max side offset from best straight line Z29-48.75 mm',round(max(abs(X-np.polyval(np.polyfit(Z,X,1),Z))),4))
print('CHECK rear X by Z 29:48 step 1',X[::4].round(3).tolist())
panels=[tree(n) for n in ['V48 intake through rear arch','Circle.004_Circle.012','Circle.012_Circle.013']]
def h(x,y):
 return max(p.z for b in panels if (p:=b.ray_cast((x,y,65),(0,0,-1))[0]))
print('CHECK center heights X40-94 step 2',np.round([h(x,0) for x in range(40,95,2)],4).tolist())
for y in (17,19,21):
 heights=np.array([h(x,y) for x in np.arange(58,93,.5)])
 print('CHECK Y',y,'RMS second difference mm over 0.5 mm samples',round(np.mean(np.diff(heights,2)**2)**.5,5))
# Cross the inner face diagonally, measuring reversals back toward the center.
def reversal(x):
 ys=[body.ray_cast((x,19,51.55-.36*x+s-19),(0,1,-1))[0].y for s in np.arange(26,42,.15)]
 return max(np.maximum.accumulate(ys)-ys)
print('CHECK maximum Y reversal X70-94 mm',max(map(reversal, np.arange(70,94.1,.5))))
for name in ['V48 intake through rear arch','Circle.004_Circle.012','Circle_Circle.002']:
 ob=bpy.data.objects[name]
 m=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 m.calc_loop_triangles()
 t=np.array([f.vertices[:] for f in m.loop_triangles])
 v=np.array([p.co[:] for p in m.vertices])
 x,y,z=v[t].mean(1).T
 t=t[(x>36)&(y>16)&(z>12)]
 b=BVHTree.FromPolygons(v,t,all_triangles=True)
 hits=sum(1 for i,j in b.overlap(b) if i<j and not set(t[i]).intersection(t[j]))
 print('CHECK',name,'positive side nonadjacent triangle overlaps',hits)
 assert hits==0
for lo,hi,low,high in [(54,95,26,36),(70,96,36,49)]:
 y=np.array([[body.ray_cast((x,19,51.55-.36*x+s-19),(0,1,-1))[0].y for x in np.arange(lo,hi,.5)] for s in np.arange(low,high,.5)])
 print('CHECK S',low,high,'longitudinal RMS second difference mm',round(np.mean(np.diff(y,2,axis=1)**2)**.5,6))
xs=np.arange(45,78.01,.125)
def peak(x):
 c=30.15+.196*(x-45)
 return max(p.z for y in np.arange(c-1.5,c+1.51,.025) if (p:=body.ray_cast((x,y,70),(0,0,-1))[0]))
zs=[peak(x) for x in xs]
line=np.polyfit(xs,zs,1)
print('CHECK rise slope and maximum height residual mm',line[0],max(abs(zs-np.polyval(line,xs))))
print('CHECK bend heights 78-106 step 2',[round(peak(x),3) for x in range(78,107,2)])
for y in [36,42,46.3]:
 radii=[]
 for a in np.linspace(-.84,.84,801):
  d=(np.sin(a),0,np.cos(a))
  radii.append(body.ray_cast((66.875,y,15.125),d)[3])
 print('CHECK arch Y',y,'radius min/max and max second difference at 0.0021 rad',min(radii),max(radii),np.max(np.abs(np.diff(radii,n=2)[::1])))
# Check the tire envelope during vertical installation as well as in position.
for side in [-1,1]:
 radial=[]
 throat=[]
 for y in side*np.linspace(34,47,53):
  for a in np.linspace(-np.pi/2,np.pi/2,361):
   d=(np.sin(a),0,np.cos(a))
   radial.append(body.ray_cast((66.875,y,15.125),d)[3] or 99)
  for z in np.linspace(2.9,15.125,145):
   for k in [-1,1]:
    throat.append(body.ray_cast((66.875,y,z),(k,0,0))[3] or 99)
 print('CHECK side',side,'upper and drop-on minimum sampled gaps mm',min(radial)-15.125,min(throat)-15.125)
 assert min(radial+throat)>15.125
for angle in [0,.35,.65]:
 print('CHECK outside Y at angle',angle,'and R19,20,21,22', [round(body.ray_cast((66.875+r*np.sin(angle),60,15.125+r*np.cos(angle)),(0,-1,0))[0].y,3) for r in [19,20,21,22]])
for name in ['tire','tire.001']:
 ob=bpy.data.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get())
 pts=[ob.matrix_world@v.co for v in ob.data.vertices]
 wheel=BVHTree.FromPolygons(pts,[p.vertices[:] for p in ob.data.polygons])
 hits=body.overlap(wheel)
 print('CHECK',name,'tire/body intersecting polygon pairs',len(hits))
 if hits:
  ys=[abs(pts[k].y) for i,j in hits for k in ob.data.polygons[j].vertices]
  print('CHECK involved tire faces span absolute Y',min(ys),max(ys))
