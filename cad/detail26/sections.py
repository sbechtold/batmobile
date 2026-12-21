"""Measure the top of the real STL at exact longitudinal and cross sections."""
import sys,numpy as np
from pathlib import Path
def section(path,axis,value,samples):
 tri=np.memmap(path,dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
 m=tri[:,:,axis]>value
 tri=tri[m.any(1)&~m.all(1)].astype(float)
 u=tri.reshape(-1,3);v=np.roll(tri,1,axis=1).reshape(-1,3)
 mask=(u[:,axis]>value)!=(v[:,axis]>value)
 u,v=u[mask],v[mask]
 p=(u+(v-u)*((value-u[:,axis])/(v[:,axis]-u[:,axis]))[:,None]).reshape(-1,2,3)
 a,b=p[:,:,1-axis].T;c,d=p[:,:,2].T
 return np.array([(c+(d-c)*(x-a)/np.where(b==a,1,b-a))[(a>x)!=(b>x)].max() for x in samples])
root=Path(sys.argv[1])
x=np.arange(29.,107.01,.25)
arc=np.sqrt(193**2-(x-8.081420832)**2)-137.403005933
for ver in (25,26):
 path=root/f'v{ver}-assembly.stl'
 z=section(path,1,0,x)
 print('V',ver,'max vertical deviation from arc',round(abs(z-arc).max(),3),'mm at X',x[abs(z-arc).argmax()],'rising steps',sum(np.diff(z)>0))
 print('X29 through X107 at 6 mm intervals',z[::24].round(2))
 print('Hood X-65 center to +/-12 mm at 3 mm intervals',section(path,0,-65,np.arange(-12,13,3)).round(2))
assert np.all(np.diff(z)<0) and abs(z-arc).max()<.10
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(2000,484),'#20262d')
draw=ImageDraw.Draw(im)
def label(x,y,t,color='#e2ebf4',size=31):
 draw.text((x,y),t,font=ImageFont.truetype('DejaVuSans.ttf',size),fill=color)
label(55,25,'Hood cross-section',size=36)
label(1050,25,'Intake crown to afterburner',size=36)
for ver,color in [(25,'#eca772'),(26,'#66e0d5')]:
 path=root/f'v{ver}-assembly.stl'
 label(600+(ver-25)*150,30,f'V{ver}',color)
 for axis,pos,u,x0,y0,scale in [(0,-65,np.linspace(-15,15,301),515,40.1,29),(1,0,x,1110,54.5,10)]:
  values=section(path,axis,pos,u)
  coords=list(zip(x0+(u-(0 if axis==0 else 29))*scale,137+(y0-values)*scale))
  draw.line(coords,fill=color,width=6,joint='curve')
label(60,415,'30 mm across the hood at X −65',size=26)
label(1050,415,'78 mm along the centerline, X29 to X107',size=26)
im.save(root/'curves26.png')
def triangles(v):
 return np.memmap(root/f'v{v}-assembly.stl',dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
a,b=triangles(25),triangles(26)
assert a.shape==b.shape
changed=(a!=b).any(axis=2)
print('Changed vertices bounded by',a[changed].min(0),a[changed].max(0))
assert not changed[(abs(a[:,:,1])>=23)|(a[:,:,2]<=25)].any()
print('Identical coordinates outside absolute Y23 and below Z25.')
