from records import *
from body import weight
a,b,i,j=compare()
v=pts(a[i])
x,y,z=v.transpose(2,0,1)
assert np.all(weight(v.reshape(-1,3).astype(float)).reshape(-1,3).max(1)>0)
assert np.all(np.hypot(x-66.875,z-11.4)>16.85)
assert abs(y).min()>32 and x.max()<63 and z.min()>17.6 and z.max()<35.8
print(len(a)-len(i),'unchanged V132 triangle records. No changed face outside shoulder mask or on wheel lip.')
