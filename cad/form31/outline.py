"""Planform stations measured from the overhead silhouette. Preserve inner frame."""
from pathlib import Path
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
D=Path('build/m31')
r=vtk.vtkSTLReader();r.SetFileName(str(D/'sub.stl'));r.Update()
mesh=r.GetOutput();p=vtk_to_numpy(mesh.GetPoints().GetData());f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
p[:]=np.load(D/'vertices.npy');p[:,2]+=3
x,y,z=p.astype(float).T
def curve(xx,dd):return PchipInterpolator(xx,dd)(np.clip(x,xx[0],xx[-1]))
def ramp(q):
 u=np.clip(q,0,1);return u*u*(3-2*u)
front=curve([-117,-110,-104,-100,-96,-91,-86,-80,-71,-64,-58,-52,-44,-37,-28,-17,0],[0,.2,-2.1,-3.6,-3.1,-2.15,-1,-.73,-.55,-.3,-.18,-.3,1.2,1.65,1.2,.5,0])
rear=curve([-8,0,8,12,15,18,22,25,29,35,42,55,70,83,88,96,102,110],[0,-.65,0,.5,-1,-4.5,-7.2,-5.25,-4.8,-3.0,-.5,-.35,-.1,-1.25,-1.85,-3.05,-3.1,0])
y+=np.sign(y)*(front*ramp((abs(y)-29)/12)+rear*ramp((abs(y)-26)/17)*(1-ramp((z-34)/11)))
p[:,1]=y
exec(Path(__file__).with_name('save.py').read_text())
