import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,vtk
from matplotlib.ticker import MultipleLocator
def sample(ver):
 r=vtk.vtkSTLReader();r.SetFileName('out/V%d-shell.stl'%ver);r.Update()
 a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
 def z(x,y):
  p=vtk.vtkPoints()
  a.IntersectWithLine([x,y,58],[x,y,24],1e-6,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  return max(p.GetPoint(i)[2] for i in range(p.GetNumberOfPoints()))
 return z
fig,axes=plt.subplots(1,2,figsize=(11,6.8))
fig.subplots_adjust(left=.07,right=.965,bottom=.15,top=.80,wspace=.15)
fig.text(.07,.923,'Cockpit roof   /   Layer contours',fontsize=20,weight='bold',color='#182e42')
fig.text(.07,.87,'Top view, front at left. Each line marks a 0.12 mm increase in height.',fontsize=12,color='#33495e')
for ax,ver in zip(axes,[146,147]):
 z=sample(ver)
 X=np.linspace(-4,21,151);Y=np.linspace(-15,15,181)
 Z=np.array([[z(x,y) for x in X] for y in Y])
 levels=np.arange(0,50,.12)
 ax.set_facecolor('#eff4f7')
 ax.contour(X,Y,Z,levels=levels,colors=['#154a67' if ver==146 else '#006955'],linewidths=.85)
 ax.set_title(f'V{ver}',loc='left',weight='bold',color='#192e41')
 ax.set_aspect('equal')
 ax.set_xlabel('X  (mm)');ax.set_ylabel('Y  (mm)')
 ax.xaxis.set_major_locator(MultipleLocator(5))
 for spine in ax.spines.values():spine.set_color('#b8cbd4')
 ax.tick_params(colors='#3f5267')
 print(ver,'X, transverse spread in mm at |Y| <= 14, occupied 0.12 mm levels')
 for x in [0,5,10,15,20]:
  vals=np.array([z(x,y) for y in np.linspace(-14,14,141)])
  print(x,round(np.ptp(vals),4),len(np.unique(np.floor(vals/.12))))
 print('Slot profiles at Y=8')
 for x in [-19.02,-18.06,-17.11]:print(x,round(z(x,8),3))
fig.text(.07,.045,'STL height sections only. Actual toolpaths depend on layer settings and slicer configuration.',fontsize=10,color='#33495e')
fig.savefig('out/V147-layers.png',dpi=150)
