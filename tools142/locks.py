from records import *
a,b,i,j=compare()
def unique(v):
 return np.unique(v.copy().reshape(-1,3).view('V12'))
for p,q in [(a[i],b[j]),(b[j],a[i])]:
 v=np.setdiff1d(unique(pts(p)),unique(pts(q))).view('<f4').reshape(-1,3)
 x,y,z=v.T
 r=np.hypot(x-66.875,np.maximum(z-11.4,0)*16.58/16.8)
 print('Min radius in arch coordinates',r.min(),'min X',x.min(),'min |Y|',abs(y).min(),'max Z',z.max())
 assert r.min()>17.4 and x.min()>37.4 and abs(y).min()>43.45 and z.max()<34.2
 from body import line
 distance=abs(abs(y)-z-line(x))
 print("Closest changed vertex to crease in section coordinates",distance.min())
 assert distance.min()>.024 and x.min()>51 and x.max()<88 and abs(y).min()>43.54
print(len(a)-len(i),'original triangles retained')
