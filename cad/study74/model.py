import bpy, sys, math, bmesh
from pathlib import Path
from math import sin,cos,pi,sqrt
P=Path(sys.argv[-1]).resolve()
body=bpy.data.objects['Circle_Circle.002']
def ease(x):
 t=min(1,max(0,x))
 return t*t*(3-2*t)
def rib(i,start,end,z0,peak,inside,outside):
 verts=[]; faces=[]
 sides=96
 for j in range(161):
  t=j/160
  x=start+t*(end-start)
  g=ease(t/.94)
  tip=ease((t-.76)/.24)
  mid=30.15+.196*(x-45)-i*.83
  h=z0+(peak-z0)*(1-(1-t)**2)-1.15*t**5
  left=mid-(1+g*(mid-inside-1))
  right=mid+1+(outside-mid-1)*g
  # A curved triangular section, tapered to a swept outer point.
  for k in range(sides):
   a=k*2*pi/sides
   u=cos(a)
   y=left+(right-left)*(.5+.5*u)
   # The trailing contour rolls around the fin and recedes at the inboard end.
   X=x-g*(1.35*(1-u)**2+.25*(1-u))
   thick=(3.56-.09*i)*sin(a)*(.08+.92*(1-abs(u))**1.15)
   z=h-g*(3.05*u*u-1.65*max(0,u)**6+.50*u)+thick*(1-.70*tip)
   X-=tip*(1-u*u)*.48
   verts.append((X,y,z))
   if j:
    p=(j-1)*sides+k;q=(j-1)*sides+(k+1)%sides
    faces.append((p,q,q+sides,p+sides))
 for base in (0,160*sides):
  for k in range(sides//2):
   strip=list(dict.fromkeys(base+l%sides for l in (k,k+1,-k-1,-k)))
   faces.append(tuple(strip if base else strip[::-1]))
 name='V74 rib '+str(i+1)
 m=bpy.data.meshes.new(name)
 m.from_pydata(verts,[],faces);m.update()
 o=bpy.data.objects.new(name,m)
 bpy.context.collection.objects.link(o)
 for p in m.polygons:p.use_smooth=True
 for mat in body.data.materials:m.materials.append(mat)
 o.color=body.color
 mirror=o.modifiers.new('XZ symmetry','MIRROR')
 mirror.use_axis=(False,True,False)
rib(0,68,112.4,39,49.1,31.3,47.1)
rib(1,77,109.6,34,41.8,30.8,46.1)
rib(2,85,106.9,30,34.8,30.4,44.8)
# A shared tapered fillet under the ribs, fading below the crown and at the foot.
verts=[]; faces=[]
for j in range(161):
 z=26+j*26/160
 g=ease((z-30.6)/4.3)*ease((52-z)/5)
 x=102.55+.254*(z-28)+.0064*(z-28)**2
 y=36.9+.20*(z-29)
 for k in range(96):
  a=2*pi*k/96
  u=cos(a)
  reach=(1.1+g*(3.5+.6*cos((z-34)*2*pi/7.2)))
  h=z-2.35*g*u*u
  X=x-4.7-5*g+(2.8+5*g+g*(2.9+.52*cos((z-34)*2*pi/7.2)))*sin(a)-.55*g*(1-u)
  verts.append((X,y+u*reach-g*(1-sin(a)),h))
  if j:
   p=(j-1)*96+k;q=(j-1)*96+(k+1)%96
   faces.append((p,p+96,q+96,q))
for base in (0,160*96):
 for k in range(48):
  strip=list(dict.fromkeys(base+l%96 for l in (k,k+1,-k-1,-k)))
  faces.append(tuple(strip[::-1] if base else strip))
m=bpy.data.meshes.new('Rib fillet')
m.from_pydata(verts,[],faces);m.update()
o=bpy.data.objects.new('V74 rib fillet',m)
bpy.context.collection.objects.link(o)
for p in m.polygons:p.use_smooth=True
for mat in body.data.materials:m.materials.append(mat)
o.color=body.color
o.modifiers.new('XZ symmetry','MIRROR').use_axis=(False,True,False)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V74-study.blend'),compress=True)
