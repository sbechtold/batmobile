from build_wheels import *
import sys
sys.path.insert(0,str(P.parent/'rev4'))
import voxel_shell as vs
import shutil
def raster(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();poly=r.GetOutput()
 b=np.array(poly.GetBounds()).reshape(3,2).T
 shutil.copy(path,vs.W/'components'/path.name)
 sl,ma=vs.materialize(dict(bounds=b.tolist(),file=path.name));full=np.zeros(vs.SHAPE,bool); full[sl]=ma;return full
shell=raster(P.parent/'rev5/out/batmobile-drive-clearance-body-v4-assembly.stl')
ch=cq.importers.importStep(str(P.parent/'rev6/out/batmobile-front-drive-chassis-v5.step'))
for size,x,z,y in [('front',-72.12,10,26),('rear',66.88,15.125,31)]:
 ri=rim(size,'keyed' if size=='front' else 'free')
 ti=tire(size)
 # Deliberate TPU compression at the barrel and bead shoulders, rigid PETG hub unaffected.
 vol=ri.intersect(ti).val().Volume()
 print(size,'designed flexible bead interference volume mm3',round(vol,3),flush=True)
 for side in (-1,1):
  for name,part in [('rim',ri),('tire',ti)]:
   a=part.rotate((0,0,0),(1,0,0),-90*side).translate((x,side*y,z))
   v=a.intersect(ch).val().Volume()
   file=P/f'check-{size}-{side}-{name}.stl';cq.exporters.export(a,str(file),tolerance=.025,angularTolerance=.08)
   ma=raster(file)
   print(size,side,name,'chassis overlap mm3',round(v,3),'shell overlap mm3',round((ma&shell).sum()*vs.H**3,3),flush=True)
