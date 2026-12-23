from records import *
from body import field,frame
from profile146 import section
a,b,i,j=compare()
v=pts(a[i]).reshape(-1,3).astype(float)
v[:,1]=abs(v[:,1])
d,w=field(v,0)
print('Original triangle records retained byte for byte',len(a)-len(i))
assert np.array_equal(np.delete(a,i,axis=0),b[:len(a)-len(i)])
# Test the revised vertices against oblique rays on the source edge.
v=pts(b[j]).reshape(-1,3).astype(float)
v[:,1]=abs(v[:,1])
v=np.unique(v,axis=0)
u,p=frame(v)
delta=[]
for k in np.flatnonzero(field(v,0)[1]>0):
 x,y,z=v[k]
 delta.append((p[k]-section(x,(y-32-z+26.6+.255*x)*.5))*np.sqrt(2))
print('Normal offsets in bevel frame, mm',min(delta),max(delta))
assert min(delta)>-.1 and max(delta)<.34
