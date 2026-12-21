"""Highest intersection at 0.10 mm stations. Positive values breach the outer skin."""
import vtk,numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
D=Path('build/m92')
x=np.arange(-540,0)/10+.05
y=np.arange(-230,230)/10+.05
def scan(path,dz=0):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
 a,b,c,d,_,_=r.GetOutput().GetBounds()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 t=vtk.mutable(0.);sub=vtk.mutable(0);cell=vtk.mutable(0);hit=[0.]*3
 z=np.full((len(y),len(x)),np.nan)
 for i in np.flatnonzero((x>=a)&(x<=b)):
  for j in np.flatnonzero((y>=c)&(y<=d)):
   if loc.IntersectWithLine((x[i],y[j],60),(x[i],y[j],0),1e-7,t,hit,[0.]*3,sub,cell):z[j,i]=hit[2]+dz
 return z
roof=scan('build/m91/Batmobile-V91-exterior-proof.stl',3)
heights={}
for name in ['motor-can','strap-motor1','strap-motor0','strap-clip']:
 a=heights[name]=scan(D/'parts'/(name+'.stl'))
 diff=a-roof
 j,i=np.unravel_index(np.nanargmax(diff),diff.shape)
 print(name,'peak projection, X, Y, part Z, hood Z, protruding area mm2',np.round([diff[j,i],x[i],y[j],a[j,i],roof[j,i],(diff>0).sum()*.01],3),flush=True)
fig=plt.figure(figsize=(14,9),facecolor='#f6f8fb')
ink='#192e46'
fig.text(.065,.925,'V91 hood  /  motor clearance',fontsize=24,color=ink,weight='bold')
fig.text(.065,.88,'Nominal seated position    •    Road at Z = 0 mm    •    Front toward the left',fontsize=13,color='#486079')
ax=fig.add_axes([.08,.54,.86,.265])
j=np.argmin(abs(y-3.05))
for a,color,label in [(roof,'#193556','Hood exterior'),(heights['motor-can'],'#d87b09','Motor can'),(heights['strap-motor1'],'#c93734','Rear bridge')]:
 ax.plot(x,a[j],color=color,lw=3,label=label)
 ax.fill_between(x,a[j],roof[j],where=a[j]>roof[j],color=color,alpha=.2)
ax.set(xlim=(-51,-5),ylim=(32,38),ylabel='Height (mm)',xlabel='X (mm)')
ax.grid(alpha=.2)
ax.legend(loc='upper left',ncol=3,frameon=False)
fig.text(.08,.837,'Longitudinal section at Y = 3.05 mm',color=ink,fontsize=14,weight='bold')
fig.text(.08,.418,'Footprint above the exterior',color=ink,fontsize=14,weight='bold')
ax=fig.add_axes([.08,.095,.56,.29])
for n,a in heights.items():
 color='#d87b09' if n=='motor-can' else '#c93734'
 ax.contourf(x,y,np.isfinite(a).astype(float),levels=[.5,1.5],colors=[color],alpha=.13)
 ax.contourf(x,y,(a>roof).astype(float),levels=[.5,1.5],colors=[color])
ax.set(xlim=(-51,-5),ylim=(-19,24),xlabel='X (mm)',ylabel='Y (mm)')
ax.grid(alpha=.13)
for k,(name,title) in enumerate([('strap-motor1','Rear bridge'),('strap-motor0','Right clip (+Y)'),('strap-clip','Left clip (−Y)'),('motor-can','Motor can')]):
 d=np.nanmax(heights[name]-roof)
 fig.text(.69,.348-k*.054,title,color=ink,fontsize=13)
 fig.text(.94,.348-k*.054,f'{d:+.2f} mm',color='#c93734' if d>0 else ink,ha='right',weight='bold',fontsize=13)
fig.text(.69,.072,'Peak vertical projection at 0.10 mm spacing.\nSolid color marks exposed hardware.\nWall thickness and fit margin are additional.',fontsize=10,color='#486079',linespacing=1.5)
fig.savefig(D/'Batmobile-V92-clearance.png',dpi=150)
