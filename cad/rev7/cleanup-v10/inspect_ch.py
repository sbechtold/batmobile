import vtk, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).resolve().parent
r=vtk.vtkSTLReader();r.SetFileName(str(P.parent/'drop-in-v9/batmobile-front-drive-chassis-v7-drop-in-assembly.stl'));r.Update();m=r.GetOutput()
fig,axs=plt.subplots(2,3,figsize=(15,9))
for z,ax in zip([6.4,7,8,10,11.5,13],axs.flat):
 pl=vtk.vtkPlane();pl.SetOrigin(0,0,z);pl.SetNormal(0,0,1);c=vtk.vtkCutter();c.SetInputData(m);c.SetCutFunction(pl);c.Update();s=vtk.vtkStripper();s.SetInputConnection(c.GetOutputPort());s.Update();poly=s.GetOutput()
 for i in range(poly.GetNumberOfCells()):
  import numpy as np
  cell=poly.GetCell(i);a=np.array([poly.GetPoint(cell.GetPointId(j)) for j in range(cell.GetNumberOfPoints())]);ax.plot(a[:,0],a[:,1],c='k',lw=1)
 ax.set_xlim(-84,-45);ax.set_ylim(-20,12);ax.set_aspect('equal');ax.grid();ax.set_title('z='+str(z))
fig.savefig(P/'sections.png',dpi=120)
