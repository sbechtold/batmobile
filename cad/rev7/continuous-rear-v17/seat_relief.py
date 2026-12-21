from pathlib import Path
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parent
n='batmobile-body-v17-continuous-rear-drop-on'
r=vtk.vtkSTLReader();r.SetFileName(str(P/(n+'-assembly.stl')));r.Update();m=r.GetOutput()
p=vtk_to_numpy(m.GetPoints().GetData())
# Smooth 0.20 mm local seating relief confined to the four mount feet;
# fades to zero above z=8 mm, retaining the bore and threaded insert depth.
w=np.zeros(len(p))
for x in [-95,91]:
 for y in [-23,23]:
  rad=np.hypot(p[:,0]-x,p[:,1]-y)
  w=np.maximum(w,np.clip((5.5-rad)/1.2,0,1))
p[:,2]+=.20*w*np.clip((8-p[:,2])/1.5,0,1)
# Repeat V16's seam relief; add 0.16 mm in the remaining central seam band.
w=np.clip((p[:,0]+94)/2,0,1)*np.clip((92-p[:,0])/2,0,1)*np.clip((abs(p[:,1])-16)/2,0,1)*np.clip((30-abs(p[:,1]))/2,0,1)
p[:,2]+=.20*w*np.clip((8-p[:,2])/1.5,0,1)
w=np.clip((p[:,0]+94)/2,0,1)*np.clip((92-p[:,0])/2,0,1)*np.clip((19-abs(p[:,1]))/2,0,1)
p[:,2]+=.18*w*np.clip((8-p[:,2])/1.5,0,1)
m.GetPoints().Modified();m.Modified()
def write(m,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(m);wr.SetFileTypeToBinary();wr.Write()
write(m,P/(n+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-m.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(m);tf.Update();write(tf.GetOutput(),P/(n+'.stl'))
