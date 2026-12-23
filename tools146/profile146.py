import vtk,numpy as np,sys
r=vtk.vtkSTLReader();r.SetFileName('out/V'+'145'+'-shell.stl');r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def section(x,d):
 h=26.6+.255*x
 pts=vtk.vtkPoints();a.IntersectWithLine([x,32+d+6,h-d+6],[x,32+d-6,h-d-6],.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return max([pts.GetPoint(i)[1]-32-d for i in range(pts.GetNumberOfPoints())],default=-9)
if __name__=='__main__':
 from scipy.ndimage import gaussian_filter1d
 from body import center
 for ver in [145,146]:
  r.SetFileName(f'out/V{ver}-shell.stl');r.Update()
  a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
  print('Revision',ver,'X, width across crest (mm), peak offset, peak normal height')
  for x in range(23,46):
   ds=np.arange(-1.1,1.11,.01)
   v=np.array([section(x,d+center(x)) for d in ds])
   dv=np.gradient(gaussian_filter1d(v,7),.01)
   i=v.argmax()
   lo=np.where(dv[:i]>.28)[0];hi=np.where(dv[i:]<-.28)[0]
   print(x,round((hi[0]+i-lo[-1])*.01*np.sqrt(2),3) if len(lo)*len(hi) else '-',round(ds[i],2),round(v[i],3))
