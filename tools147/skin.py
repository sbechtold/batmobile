import vtk,numpy as np,sys
r=vtk.vtkSTLReader();r.SetFileName('out/V'+'146'+'-shell.stl');r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def ray(x,y):
 pts=vtk.vtkPoints();a.IntersectWithLine([x,y,60],[x,y,0],.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array(sorted([pts.GetPoint(i)[2] for i in range(pts.GetNumberOfPoints())],reverse=True))
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RectBivariateSpline,CubicSpline
def old(X,Y):
 return np.fromiter((ray(x,y)[0] for x,y in zip(X.ravel(),Y.ravel())),float).reshape(X.shape)
def step(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def soft(a,b,k):
 return np.minimum(a,b)-np.maximum(k-abs(a-b),0)**2/(4*k)
def rim(d,width,fade):
 return step((width+.5*fade-abs(d))/fade)
def plan(x,y,t):
 # Sweep from the lower sill to the header of the wraparound glass.
 front=-14.32+6.05*t+.0042*y*y
 wide=22.11-2.18*t-.0033*np.maximum(0,x-8)**2
 r=10.8-2*t
 u=front-x+r;v=y-wide+r
 return np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(0,np.maximum(u,v))-r
def shape(x,y,lines=False):
 # Fairing from the original aft intake, excluding the old mouth and dimples.
 if not lines:
  xx=np.linspace(24,45,106);yy=np.linspace(-25,25,251)
  S=old(*np.meshgrid(xx,yy,indexing='ij'))
  S[:26,:]=S[26,:]
  for j in np.flatnonzero((abs(yy)>15)&(abs(yy)<21)):
   S[:58,j]=S[58,j]
  aft=RectBivariateSpline(xx,yy,gaussian_filter(S,(3.1,2.6)))
  zback=aft.ev(np.maximum(29.5,x),y)
 # The forward vents alone follow the crown of the cowl.
 floor=31.12-.01145*y*y+.000006*y**4+.35*step((x+18)/5)
 base=CubicSpline([-22,-14,-9,-4,1,9,16,22,26,32,42],[27.4,27.4,28.38,29.58,30.2,30.58,31.7,33.38,34.75,36,35])(x)
 floor=floor*(1-step((x+14)/13))+base*step((x+14)/13)
 # Continue the cowl around the outboard windshield corners over the cavity.
 floor+=1.32*step((x+15.6)/8.7)*step((3-x)/9.6)*step((y-7)/10.9)*step((23.45-y)/3.52)
 roof=soft(38.62+.196*x,43.28,.54)-.00031*y*y-.018*np.maximum(y-14,0)**2
 lo=np.full_like(x,-.55);hi=np.full_like(x,1.7)
 for _ in range(26):
  t=(lo+hi)*.5
  sel=plan(x,y,t)<0
  lo=np.where(sel,t,lo);hi=np.where(sel,hi,t)
 slope=(roof-floor)*t
 cap=soft(roof,-soft(-floor,-floor-slope,1.28),2.12)
 # Rounded pane corners at the divider and the tapering side returns.
 h=(t-.128)*7.7
 g=(.883-t)*7.7
 tail=23.68-3.95*t
 d=soft(soft(h,g,1.0),tail-x,5.65)
 d=soft(d,y-.81,1.05)
 if lines:return d
 glass=step((d+.035)/.42)
 scale=1+.72*step((y-14)/6)
 cap+=scale*(.18*rim(d+.205,.205,.24)-.62*glass-.32*rim(d-.36,.198,.25))
 # Trace the sliding panel all the way around the front and over the roof.
 seam=plan(x,y,-.11)
 join=26.43-3.46*step(t)-.006*(y*y-289)*step(t)
 track=soft(-seam,join-x,1.2)
 cap-=.61*rim(track,.284,.305)
 cap+=.072*rim(track-.52,.155,.27)
 # Intake mouth. The front wall folds into the recessed throttle opening.
 lip=29.02-.009*y*y
 q=x-lip
 blend=step((q+1.25)/2.75)
 wing=step((y-10.8)/4.35)
 blend=(1-wing)*step((q+.52)/1.21)+wing*blend
 blend=blend*(1-step((y-15)/5))+step((x-25.9)/4.7)*step((y-15)/5)
 cap-=.45*step((x-25)/3)*step((13.5-y)/4)
 zback+=.29*step((34-x)/4)*step((14-y)/4)
 z=cap+(zback-cap)*blend
 # Small windows in the sloping side walls, one per side.
 dx=x-32.68;dy=(y-18.18)*1.78
 ellipse=(np.hypot((dx+.22*dy)/3.53,dy/2.58)-1)*2.58
 z+=.19*rim(ellipse-.105,.22,.32)-1.08*step((.02-ellipse)/.44)-.22*rim(ellipse+.35,.17,.22)
 # Recessed capsule slots at the foot of the glass.
 v=x+19.79-.0126*y*y
 for offset in [0,1.91]:
  line=np.hypot(v-offset,np.maximum(abs(y-9.42)-7.18,0))
  z-=.81*step((.59-line)/.31)
  z+=.062*rim(line-.646,.104,.19)
 outer=step((x+21.66)/1.24)*step((41.55-x)/3.85)*step((23.31-y)/1.15)
 outer*=1-step((y-16.95)/3.5)*step((-x-8)/4)
 raw=outer<1
 z[raw]+= (old(x[raw],y[raw])-z[raw])*(1-outer[raw])
 opening=soft(soft(q+.393,.245-q,.17),(11.85-y)*.23, .35)
 move=2.84*step(opening/.169)
 return x+move,z
