from records import *
a,b,i,j=compare()
def unique(v):
 return np.unique(v.copy().reshape(-1,3).view('V12'))
for p,q in [(a[i],b[j]),(b[j],a[i])]:
 v=np.setdiff1d(unique(pts(p)),unique(pts(q))).view('<f4').reshape(-1,3)
 x,y,z=v.T
 print('Changed vertices, X range on each portion and maximum Z')
 for k in [x<65,x>=65]:
  print(x[k].min(),x[k].max(),z[k].max())
 assert np.all(((x>35)&(x<49.5))|((x>84.3)&(x<103.7)))
 assert np.min(abs(y))>39 and z.min()>0 and z.max()<6
print(len(a)-len(i),'original triangles retained')
