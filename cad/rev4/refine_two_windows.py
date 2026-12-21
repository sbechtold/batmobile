"""Two uninterrupted wraparound canopy windows, with center pillar and rear taper."""
from voxel_shell import *
orig=np.load(W/'shell-refined.npz')['shell'];s=orig.copy()
rec=next(t for t in json.loads((W/'components.json').read_text()) if t['name']=='Low wraparound sliding canopy')
sl,m=materialize(rec)
# Work in a tight crop to avoid allocating full-size distance fields.
zsl=slice(np.searchsorted(Z,33),np.searchsorted(Z,46.5))
ysl=slice(np.searchsorted(Y,-28),np.searchsorted(Y,28))
xsl=slice(np.searchsorted(X,-25),np.searchsorted(X,33))
box=(zsl,ysl,xsl);c=np.zeros(SHAPE,bool);c[sl]=m
c=c[box].copy();b=s[box].copy()
zz,yy,xx=np.meshgrid(Z[zsl],Y[ysl],X[xsl],indexing='ij')
# One continuous pane on each side: frontal glass smoothly curves onto the side.
# Rear and top boundaries sweep toward the roof; center divider remains uncut.
progress=np.clip((xx+15)/40,0,1)
lo=35.8+.7*progress
hi=42.85+1.35*progress
rear=27.3-3.0*np.clip((zz-lo)/(hi-lo),0,1)
window=(abs(yy)>=1.55)&(zz>=lo)&(zz<=hi)&(xx<=rear)
# Rounded corners / bevel by distance to the window region boundary.
window=ndi.binary_opening(window,structure=ndi.generate_binary_structure(3,1),iterations=2)
interior=ndi.distance_transform_edt(window,sampling=H)
exterior=ndi.distance_transform_edt(~window,sampling=H)
for k in range(c.shape[0]):
 # Side/front continuous section; no separate viewing-direction cuts.
 inside=ndi.distance_transform_edt(c[k],sampling=H)
 outside=ndi.distance_transform_edt(~c[k],sampling=H)
 depth=.35+.95*np.minimum(interior[k],1.0)
 cut=window[k]&((c[k]&(inside<=depth))|(~c[k]&(outside<=.65)))
 b[k][cut]=False
 # Reinforce immediately behind recessed panes staying within canopy envelope.
 backing=window[k]&c[k]&(inside>depth)&(inside<=depth+3.0)
 b[k][backing]=True
 # Narrow embossed reveal along boundary (not across the middle of the pane).
 frame=(~window[k])&(exterior[k]<=.65)&(~c[k])&(outside<=.45)
 # restrict to genuine outer canopy surface, keep the cabin base/roof margins
 frame&=(zz[k]>=35.0)&(zz[k]<=45.0)
 b[k][frame]=True
s[box]=b
s,_,counts=largest(s)
print('changed mm3',round((s^orig).sum()*H**3,2))
np.savez_compressed(W/'shell-two-windows.npz',shell=s)
