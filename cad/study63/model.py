import sys,bpy,numpy as np
from pathlib import Path
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
from mathutils import Vector
def render(n,loc,tgt,scale,res):
 cam.location=loc
 cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(n+'.png'))
 bpy.ops.render.render(write_still=True)
from mathutils.bvhtree import BVHTree
body=bpy.data.objects['Circle_Circle.002']
def ease(v):
 t=np.clip(v,0,1)
 return t**3*(10-15*t+6*t*t)
def coords(o):
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 return v.reshape(-1,3)
def put(o,v):
 o.data.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
 o.data.update()
def views(prefix):
 render(prefix+'rear',(300,0,36),(77,0,26),108,(1400,780))
 render(prefix+'angle',(225,-119,87),(83,0,26),121,(1400,850))
 render(prefix+'side',(67,-300,28),(67,0,28),127,(1400,690))
def coverage(label):
 t=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
 for sign,name in [(-1,'tire'),(1,'tire.001')]:
  o=sc.objects[name]
  box=np.array([o.matrix_world@Vector(p) for p in o.bound_box])
  outer=max(sign*box[:,1])
  gaps=[]
  for X in np.linspace(min(box[:,0]),max(box[:,0]),155):
   # Check a vertical line beyond even the widest part of the tread.
   p=t.ray_cast((X,sign*(outer+.25),65),(0,0,-1))[0]
   if p is None or p.z<15.125+np.sqrt(max(0,15.125**2-(X-66.875)**2)): gaps.append(X)
  assert not gaps
  print("CHECK",label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
a=coords(body)
x,y,z=a.astype(float).T
# Positive-Y master. A continuous section between fin and rolled wheel shoulder.
from scipy.ndimage import gaussian_filter1d
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
xx=np.arange(28.,110.,.25)
peaks=[max(p.z for i in range(260,470,2) if (p:=b.ray_cast((X,i/10,65),(0,0,-1))[0])) for X in xx]
H=np.interp(x,xx,gaussian_filter1d(peaks,6))
line=30.15+.196*(x-45)
dx=x-66
h=38.15-.0123*dx**2-.0000022*dx**4
outer=48.18-.0008*(x-60)**2-.004*np.maximum(x-80,0)**2
# Preserve the crest tangent and build the shoulder with a degree-five Bezier.
z0=H-2.6
y0=line+1.475-.088*2.6
y5=outer
z5=h-5.3
L=y5-y0
D=np.maximum(z0-h,1.0)
Y=[y0,y0-.088*.68*D,y0+.055*L,y5-2.5,y5,y5]
Z=[z0,z0-.68*D,h+.05,h-.45,h-2.4,z5]
def loft(C,t):
 u=1-t
 return C[0]*u**5+5*C[1]*u**4*t+10*C[2]*u**3*t**2+10*C[3]*u**2*t**3+5*C[4]*u*t**4+C[5]*t**5
# Intersect parallel diagonals through each vertex to avoid a fold at the shoulder.
q=y-z
lo=np.zeros_like(x)
hi=lo+1
for _ in range(23):
 t=(lo+hi)/2
 below=loft(Y,t)-loft(Z,t)<q
 lo=np.where(below,t,lo)
 hi=np.where(below,hi,t)
shift=loft(Y,t)-y
r=np.hypot(x-66.875,z-15.125)
w=ease((x-31)/18)*ease((103-x)/18)*ease((y-25)/5)
w*=ease((r-18.55)/3.35)*ease((z-17)/7)
w*=ease((q-y0+z0)/3.6)*ease((y5-z5-q)/5.5)
# Keep interior and reverse side of the blade fixed.
w*=ease((y-line+.088*(H-z)+2.45)/1.9)
v=a.copy()
v[:,1]+=w*shift
v[:,2]+=w*shift
print('CHECK maximum diagonal displacement mm',round(np.max(abs(w*shift))*2**.5,3))
# Filter the residual join in physical space, independent of mesh density.
put(body,v)
bpy.context.view_layer.update()
from scipy.ndimage import gaussian_filter,map_coordinates
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def surface(X,Q):
 p=b.ray_cast((X,62,62-Q),(0,-1,-1))[0]
 return p.y if p else 0
grid=np.array([[surface(X,Q) for Q in np.arange(-14,33,.4)] for X in np.arange(53,109,.4)])
smooth=gaussian_filter(grid,(4.8,5.6))
hit=map_coordinates(grid,[(x-53)/.4,(q+14)/.4],order=1)
target=map_coordinates(smooth,[(x-53)/.4,(q+14)/.4],order=3)
gain=ease((x-65)/14)*ease((101-x)/6)*ease((q+7)/6)*ease((24-q)/7)
gain*=ease((z-21)/5)*ease((H-z-2)/5)*ease((r-18.7)/4)*ease((.6-abs(hit-v[:,1]))/.5)
delta=gain*(target-v[:,1])
v[:,1]+=delta
v[:,2]+=delta
put(body,v)
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(P/"Batmobile-V63-study.blend"),compress=True)
coverage('V63')
render('root',(126,-209,101),(76,-36,40),94,(1440,900))
render('top',(69,0,300),(69,0,0),116,(1400,1250))
views('new')
