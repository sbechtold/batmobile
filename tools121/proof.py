from mesh import *
tire=M(t.load(dest/'V121-front-snap.stl'))
coupon=(tire^box(-14,14,-14,14,14.36,17)).translate((0,0,-14.36))
p=dest/'V121-letter-test.stl'
mesh(coupon).export(p)
b=t.load(p)
print('Test ring',b.extents,b.volume,b.is_volume,b.body_count)
assert b.is_volume and b.body_count==1 and b.area_faces.min()>0
