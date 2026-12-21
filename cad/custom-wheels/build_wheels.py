"""Parametric PETG wheel / TPU tire CAD, mm. CadQuery 2.x.
Measured original LEGO axle cross 4.66 mm span and 1.75 mm arm.
Bore sizes are provisional and have to be calibrated to the actual printed or genuine axle.
"""
from pathlib import Path
import math
import cadquery as cq
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parent; OUT=P/'out'; OUT.mkdir(exist_ok=True)
# finished diameter, width, rigid barrel radius, flange radius
SIZES={'front':(20.,12.,7.25,8.05),'rear':(30.25,16.,11.30,12.15)}
BORE_D=4.95; BORE_W=2.05
FREE_D=5.2
def rev(points):
 return cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1))
def cross(d,w,z,h):
 a=cq.Workplane('XY').workplane(offset=z).rect(d,w).extrude(h)
 b=cq.Workplane('XY').workplane(offset=z).rect(w,d).extrude(h)
 return a.union(b)
def circlecut(rad,z,h):
 return cq.Workplane('XY').workplane(offset=z).circle(rad).extrude(h)
def barrel_profile(w,b,f):
 # Thick flange and tapered lead-in at each end. Tire stretches over lip,
 # then rests captive in central barrel groove. Back face is flat.
 return [(0,0),(f-.50,0),(f,.55),(f,1.05),(b,1.85),(b,w-1.85),
  (f,w-1.05),(f,w-.55),(f-.50,w),(0,w)]
def torque_keys(size,socket=False):
 od,w,b,f=SIZES[size]
 tw=1.5 if size=='front' else 2.0
 length=w*.36
 # protruding barrel keys engage matching recesses inside TPU. Keep below flange diameter.
 dx=1.0 if socket else .75
 a=cq.Workplane('XY').box(dx,tw+(.35 if socket else 0),length+(.6 if socket else 0))
 if not socket:a=a.edges().chamfer(.18)
 a=a.translate((b+.12,0,w/2))
 return [a.rotate((0,0,0),(0,0,1),60*k) for k in range(6)]
def rim(size,mode='keyed',d=BORE_D,arm=BORE_W):
 od,w,b,f=SIZES[size]
 p=rev(barrel_profile(w,b,f))
 for key in torque_keys(size):p=p.union(key)
 # recessed turbine design: dish cut, retain annular rim & central integral raised hub
 face_r=f-1.15
 dish=rev([(3.65,w-.78),(face_r-.70,w-.78),(face_r,w-.13),(face_r,w+.1),(3.65,w+.1)])
 if size=='rear':
  dish=rev([(3.85,w-1.05),(face_r-.9,w-1.05),(face_r,w-.15),(face_r,w+.1),(3.85,w+.1)])
 p=p.cut(dish)
 # sculpted swept vent pockets through the recessed dish floor, not through rear face.
 # five/six broad vanes with tapered rounded ends (capsule-ended slots), slightly canted.
 n=5 if size=='front' else 7
 inner=4.05 if size=='front' else 4.45; outer=face_r-.6
 L=outer-inner; width=1.15 if size=='front' else 2.1
 radial=(outer+inner)/2
 for i in range(n):
  a=360*i/n
  q=(cq.Workplane('XY').workplane(offset=w-(1.48 if size=='front' else 1.95))
    .slot2D(L+width*.45,width,angle=22).extrude(2.3).translate((radial,0,0))
    .rotate((0,0,0),(0,0,1),a))
  p=p.cut(q)
 # small hub ring recess outside cross, central solid boss retains bearing strength
 p=p.cut(rev([(3.15,w-.24),(3.50,w-.24),(3.50,w+.1),(3.15,w+.1)]))
 # axial hub bore through rim. Lead-in chamfer on both ends makes it easier to slide axle.
 if mode=='free':
  p=p.cut(circlecut(FREE_D/2,-.1,w+.2))
  p=p.cut(rev([(0,-.1),(FREE_D/2+.3,-.1),(FREE_D/2,.30),(0,.30)]))
  p=p.cut(rev([(0,w-.30),(FREE_D/2,w-.30),(FREE_D/2+.30,w+.1),(0,w+.1)]))
 else:
  p=p.cut(cross(d,arm,-.1,w+.2))
  # short tapered cross lead-in from the print-bed face and outer face, preserves full-depth engagement
  for z0,flip in [(0,False),(w,True)]:
   sec=cross(d+.55,arm+.40,-.12,.45)
   if flip:sec=sec.translate((0,0,w-.33))
   p=p.cut(sec)
 return p.clean()
def tire(size):
 od,w,b,f=SIZES[size];R=od/2
 # TPU inside profile has end lips that capture rim flange, with central light interference.
 # Both end faces planar, symmetric. Beads stretch over PETG lip; no adhesive required.
 inside=[(f-.27,0),(f+.08,.55),(f+.08,1.05),(b-.10,1.85),
         (b-.10,w-1.85),(f+.08,w-1.05),(f+.08,w-.55),(f-.27,w)]
 c=.62 if size=='front' else .9
 outer=[(R-c,0),(R-.13,.48),(R,1.1)]
 # three shallow continuous longitudinal tread grooves, sides beveled.
 grooves=[w*.28,w*.50,w*.72]
 g=.38 if size=='front' else .55
 dep=.32 if size=='front' else .48
 for z in grooves:outer.extend([(R,z-g),(R-dep,z-g*.52),(R-dep,z+g*.52),(R,z+g)])
 outer += [(R,w-1.1),(R-.13,w-.48),(R-c,w)]
 p=rev(outer+inside[::-1])
 for socket in torque_keys(size,True):p=p.cut(socket)
 # angled short shoulder tread notches, alternating left and right. Retain full central lands.
 n=24 if size=='front' else 32
 for i in range(n):
  ang=360*i/n
  for z,sign in [(w*.155,1),(w*.845,-1)]:
   # shallow box on outer surface, tilted in tangent/axial plane; radial depth .40/.55
   depth=.42 if size=='front' else .57
   q=cq.Workplane('XY').box(depth+.5,.70 if size=='front' else .90,w*.16,centered=(True,True,True))
   q=q.rotate((0,0,0),(1,0,0),sign*23).translate((R-depth/2+.20,0,z)).rotate((0,0,0),(0,0,1),ang+(0 if sign==1 else 180/n))
   p=p.cut(q)
 return p.clean()
def test():
 # four separate upright 6mm deep PETG cross bore coupons with dim labels on top (A-D)
 parts=[]
 vals=[('P',4.50,1.65),('Q',4.65,1.80),('A',4.75,1.85),('B',4.95,2.05),('C',5.15,2.25),('D',5.35,2.45)]
 for i,(label,d,w) in enumerate(vals):
  p=cq.Workplane('XY').rect(12,12).extrude(6).cut(cross(d,w,-.1,6.2))
  p=p.cut(cross(d+.55,w+.40,-.1,.43))
  # engrave ID on top beside cross opening
  t=cq.Workplane('XY').workplane(offset=5.65).center(0,4.45).text(label,2.0,.6,combine=False)
  p=p.cut(t)
  parts.append(p.translate((i*15,0,0)).val())
 return cq.Compound.makeCompound(parts)
def save(p,name,count=1,step=True):
 solid=p.val() if isinstance(p,cq.Workplane) else p
 assert solid.isValid(),name
 assert len(solid.Solids())==count,(name,len(solid.Solids()))
 cq.exporters.export(p,str(OUT/(name+'.stl')),tolerance=.012,angularTolerance=.08)
 if step:cq.exporters.export(p,str(OUT/(name+'.step')))
 r=vtk.vtkSTLReader();r.SetFileName(str(OUT/(name+'.stl')));r.Update();mesh=r.GetOutput()
 a=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
 _,counts=np.unique(np.sort(a[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1),axis=0,return_counts=True)
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(mesh);co.SetExtractionModeToAllRegions();co.Update()
 assert np.all(counts==2) and co.GetNumberOfExtractedRegions()==count,(name,(counts!=2).sum())
 print(name, 'bounds', [round(x,3) for x in mesh.GetBounds()], 'mesh components',count,flush=True)
if __name__=='__main__':
 for size in SIZES:
  save(rim(size,'keyed' if size=='front' else 'free'),f'batmobile-{size}-petg-rim')
  save(tire(size),f'batmobile-{size}-tpu-tire')
 save(rim('rear','keyed'),'batmobile-rear-petg-rim-keyed-optional')
 save(test(),'lego-cross-bore-fit-test',6,False)

# Optional press-on retaining collar for the exposed ends of the 100mm rear axle.
def collar(d=BORE_D,arm=BORE_W):
 p=cq.Workplane('XY').circle(3.8).extrude(2.7)
 p=p.faces('>Z or <Z').edges().chamfer(.18)
 return p.cut(cross(d,arm,-.1,2.9)).clean()
if __name__=='__main__':save(collar(),'rear-axle-retaining-collar')
