"""Selective engraving on the V88 proof, in print coordinates (mm)."""
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
r.SetFileName('../m88/Batmobile-V88-exterior-proof.stl')
r.Update()
m=r.GetOutput()
p=vtk_to_numpy(m.GetPoints().GetData()).copy()
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3).copy()
def ramp(u):
 t=np.clip(u,0,1)
 return t*t*(3-2*t)
def box(t,low,high,fade=1):
 return ramp(np.minimum(t-low,high-t)/fade)
def line(d,width=.52):
 return ramp((width-np.abs(d))/(.74*width))
def rect(x,y,l,w,r):
 a=abs(x)-l+r
 b=abs(y)-w+r
 return np.hypot(np.maximum(0,a),np.maximum(0,b))+np.minimum(0,np.maximum(a,b))-r
def details(p,mask=False):
 X,Y,Z=p.T
 x=X;y=abs(Y);z=Z
 # Rectangular doors have a round forward end and flush trailing corners.
 hood=rect(x+42,y-28.5,20,5.6,np.where(x<-42,5.4,1.1))
 fan=np.hypot(y,z-17.9)
 aft=np.minimum(abs(np.hypot(y-39.2,z-4.5)-2.36),abs(np.hypot(y-39.2,z-12.45)-2.77))
 if mask:
  return (((abs(hood)<1.5)|((abs(x+35)<8)&(abs(y-28.5)<5)))&(z>25)|
   ((x>-80)&(x<25)&(y<2)&(z>28))|
   ((x>-18)&(x<22)&(y<23)&(z>27)&((x<0)|(y>17)))|
   ((x>68)&(x<85)&(y<16)&(z>21))|
   ((x<-85)&(x>-95)&(fan<10))|
   ((x>106)&(aft<1.6))|((x>96)&(np.hypot(y,z-11.45)<9))|
   ((x>-31)&(x<-2)&(z>1)&(z<16)&(y>31))|
   ((x>21)&(x<35)&(y>35)&(z<19))|
   ((x>25)&(x<33)&(y<15)&(z>41)))
 dz=np.zeros_like(x)
 dx=dz.copy();dy=dz.copy()
 dz-=(.48*line(hood,.6)+.085*ramp(-hood/.55))*ramp((z-25)/1.2)
 for xc in np.linspace(-40,-29,6):
  d=rect(x-xc,y-28.5,.59,2.85,.55)
  dz-=.61*ramp((.23-d)/.58)*ramp((z-25)/1.2)
 # Flush center seam follows the turbine all the way to the cowl.
 dz-=.34*line(y,.56)*box(x,-78,-16,2)*ramp((z-29)/1.5)
 # Wrap a pair of fine inset lines around the sloping glass.
 for offset,half,depth in [(-13.65,22.7,.4),(-7.0,19.55,.42)]:
  d=rect(x-8,y,8-offset,half,np.where(x<6,12,2.5))
  # Only the leading edge, blended into the side rails.
  d=np.where(x>6,y-half,d)
  dz-=depth*line(d,.56)*box(x,-16,20,2)*ramp((z-26)/1.4)
 dz-=.38*line(y-1.0,.48)*box(x,-13.7,-6.9,.8)*ramp((z-29)/1.5)
 # Roof scoop throat
 dz-=.56*line(x-27.35+.009*y*y,1.03)*ramp((14-y)/2.5)*ramp((z-41)/2)
 # Trunk louvers follow the taper of the deck
 for i in range(6):
  u=x-[71.,73.,75.25,77.4,79.8,82.34][i]-.21*ramp((y-7)/7)
  dz+=(.24*line(u+.48,.54)-.4*line(u-.49,.6))*box(y,1.7,15.7-.64*i,1.05)*ramp((z-21)/2)
 # Raised radial blades within the recessed front fan
 phi=np.arctan2(z-17.9,y)
 spoke=ramp((np.cos(28*phi)+.32)/.95)
 dx+=.94*(-88.85-x)*box(x,-90.2,-86.5,.95)*box(fan,5.98,9.1,.4)
 dx-=(.63*spoke*box(fan,6.04,8.9,.43)+.45*line(fan-8.93,.42))*box(x,-90.2,-85,.96)
 exhaust=np.hypot(y,z-11.45)
 dx+=.42*line(exhaust-4.69,.51)*ramp((x-102)/1.8)
 dx-=.34*line(np.sin(8*np.arctan2(z-11.45,y)),.55)*box(exhaust,5.25,8.2,.75)*ramp((x-96)/1.8)
 dx+=.42*line(aft,.5)*ramp((x-106)/2)
 # Pipe bands, central ribbed coupling and side louvers
 for xc,h in [(-28.7,4.75),(-25.3,6.1),(-13.5,6.32),(-14,2.45),(-5.7,4.6)]:
  dy+=.32*line(x-xc,.75)*line(z-h,1.68)*box(y,32.8,38.6,.85)
 for h in np.arange(2.5,9.2,1.36):
  dy+=.36*line(z-h,.49)*line(x+17.7,1.94)*ramp((y-35)/1.3)
 for i in range(5):
  dy+=.32*line(z-3.55-i*3.25,.66)*box(x,21.8,34,1.6)*ramp((y-35)/2)
 return np.c_[dx,dy*np.sign(Y),dz]

# Split long edges only near the features. Shared midpoints avoid T-junctions.
for level in range(7):
 sel=details(p,True)
 take=sel[f].any(axis=1)
 t=f[take]
 edges=np.stack([t,np.roll(t,-1,axis=1)],axis=2)
 length=np.linalg.norm(p[edges[:,:,0]]-p[edges[:,:,1]],axis=2)
 mark=(length>.34)&(sel[edges].any(axis=2))
 if not mark.any():break
 e,idx=np.unique(np.sort(edges[mark],axis=1),axis=0,return_inverse=True)
 mid=np.full(t.shape,-1)
 mid[mark]=idx.ravel()+len(p)
 p=np.vstack([p,p[e].mean(1)])
 n=mark.sum(1)
 parts=[f[~take],t[n==0]]
 for count in [1,2,3]:
  q=n==count
  start=np.argmax(mark[q] if count==1 else ~mark[q],axis=1)
  order=(start[:,None]+np.arange(3))%3
  a,b,c=np.take_along_axis(t[q],order,axis=1).T
  u,v,w=np.take_along_axis(mid[q],order,axis=1).T
  if count==1:parts.extend([np.c_[a,u,c],np.c_[u,b,c]])
  if count==2:
   sw=np.linalg.norm(p[a]-p[v],axis=1)<np.linalg.norm(p[b]-p[w],axis=1)
   parts.extend([np.c_[a,b,w][~sw],np.c_[w,b,v][~sw],np.c_[a,b,v][sw],np.c_[a,v,w][sw],np.c_[w,v,c]])
  if count==3:parts.extend([np.c_[a,u,w],np.c_[b,v,u],np.c_[c,w,v],np.c_[u,v,w]])
 f=np.vstack(parts)
 print(level,len(f),flush=True)
sel=details(p,True)
delta=details(p[sel])
np.savez('patch.npz',p=p,f=f,sel=sel,delta=delta)
