"""Shape the intermediate V86 half-solid before its wheel and underside cuts."""
import numpy as np
from scipy import ndimage as nd
from pathlib import Path
def ramp(x):
 t=np.clip(x,0,1)
 return t*t*(3-2*t)

def backing(a):
 # Convert detached side detail into shallow, fully supported relief.
 sl=np.s_[423:605,129:218,17:120]
 b=a[sl]
 x=(np.arange(423,605)[:,None]-590)*.2
 z=np.arange(17,120)[None,:]*.2
 y=np.arange(129,218)[None,:,None]*.2
 face=43.4-np.argmax(b[:,::-1,:],axis=1)*.2
 nominal=35.45-.103*x
 floor=nominal-2.95
 # Rebuild both pipe runs as rounded relief with bands. All heights
 # are measured from the new floor of the relief.
 upper=6.9+3*ramp((x+32)/7.8)
 lower=6+2.1*ramp((x+13)/6)
 def tube(z0,x0,x1,bands):
  band=sum(ramp((.88-abs(x-c))/.36) for c in bands)
  r=1.12+.45*band
  d=np.hypot(z-z0,np.maximum(0,np.maximum(x0-x,x-x1)))
  return (1.48+.63*band)*np.sqrt(np.maximum(0,1-(d/r)**2))
 pipes=np.maximum(tube(upper,-32,-10.7,[-28.7,-25.3,-13.5]),tube(lower,-22.9,-3.4,[-14,-5.7]))
 coupling=ramp((2.15-abs(x+17.7))/.52)*ramp((4.95-abs(z-8.9))/.7)
 boss=np.hypot(x+7.35,z-15.05)
 relief=np.maximum.reduce([pipes,coupling*(2.68+.37*np.cos(4.65*(z-8.9))),1.04*ramp((3.32-boss)/.64)+1.21*ramp((1.55-boss)/.52)])
 lip=floor+relief
 weight=ramp((x+32.5)/1.15)*ramp((1.1-x)/3.8)*ramp((21.45+.25*x-z)/1.25)
 weight*=1-ramp((face-nominal+.92)/.72)*ramp((z-12)/1.8)
 # Keep the angled inlet clear.
 weight*=1-ramp((x+3.7)/1.8)*ramp((face-34.8)/1.1)
 target=face+weight*(lip-face)
 write=(weight[:,None,:]>.001)&(z[:,None,:]>=3.6)
 b[:]=np.where(write,y<=target[:,None,:],b)

def fair(s):
 # Smooth along the ridges more than across them. Fade to zero at the
 # trailing ends, upper bevel, wheel lip and the center deck.
 sl=np.s_[810:1156,76:236,87:296]
 b=s[sl]
 x,y,z=np.ogrid[810:1156,76:236,87:296]
 x=(x-590)*.2
 y=y*.2
 z=z*.2
 edge=102+.29*(z-26)+.0039*(z-26)**2
 h=55.34-.0089*(x-100)**2
 w=ramp((x-48)/11)*ramp((y-19)/5)*ramp((edge-x-2)/5)*ramp((h-z-.55)/2.4)
 root=ramp((36-y)/5)*ramp((z-20)/6)*ramp((87-x)/10)
 folds=ramp((z-29)/4)*ramp((x-63)/12)*ramp((44-y)/3)
 w*=np.maximum(root,folds)*ramp((np.hypot(x-66.875,z-15.125)-22)/3+ramp((36-y)/3))
 # Extend the transition at the roots, retain a tighter radius on ridges.
 blend=nd.gaussian_filter(b,(4.3,2.2,1.7))
 soft=nd.gaussian_filter(b,(5.4,3.5,3.5))
 blend+=.39*(blend-nd.gaussian_filter(b,(5,5,5)))*(1-root)
 blend+=(soft-blend)*root
 b+=w*(blend-b)
