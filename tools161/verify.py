from build import *
a=records(src)
b=records('out/V161-shell.stl')
p=pts(a)
keep=np.ones(len(a),bool)
for zone in ['hood',1,-1]:
 keep &= ~select(p,zone)
assert np.array_equal(a[keep],b[:keep.sum()])
print('Byte-for-byte unchanged V160 records outside the three patches',keep.sum())
print('Outside records altered',0)
