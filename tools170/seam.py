from records import *
p=pts(records('out/V170-shell.stl'))
# First strip block in build.loft starts directly after the unchanged triangles.
# Find it from the fixed number of generated faces after cutting.
from build import src,cut
loss,fringe,loops=cut(pts(records(src)))
first=len(records(src))-len(loss)
j=126+27+24+8
v=p[first+j*1024:first+(j+23)*1024,0].reshape(23,1024,3).astype(float)
r=np.hypot(v[:,:,1],v[:,:,2]-17.9)
width=r[-1]-r[0]
depth=v[11,:,0]-v[0,:,0]
print('Radial seam width range across 1024 sections',width.min(),width.max())
print('Axial depth range',depth.min(),depth.max())
assert np.allclose(width,.56,atol=.00002) and np.allclose(depth,.275,atol=.00002)
