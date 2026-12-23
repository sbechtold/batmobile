from records import *
from body import field
a,b,i,j=compare()
v=pts(a[i])
p=v.reshape(-1,3).astype(float)
assert np.all(np.maximum(field(p,0)[1],field(p,1)[1]).reshape(-1,3).max(1)>0)
x,y,z=p.T
assert abs(y).min()>40.5 and z.max()<35.2 and z.min()>17
# No original vertex of the opening or inboard surfaces removed.
def unique(v):
 return np.unique(v.copy().reshape(-1,3).view('V12'))
old=np.setdiff1d(unique(pts(a[i])),unique(pts(b[j]))).view('<f4').reshape(-1,3)
x,y,z=old.T
assert np.hypot(x-66.875,z-11.4).min()>17.4
assert abs(y).min()>41.6 and z.min()>18.35
print(len(a)-len(i),'unchanged original triangles. All edits confined to the outer quarter and clear of the wheel opening.')
