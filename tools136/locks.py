from records import *
a,b,i,j=compare()
def unique(v):
 return np.unique(v.copy().reshape(-1,3).view('V12'))
for p,q in [(a[i],b[j]),(b[j],a[i])]:
 v=np.setdiff1d(unique(pts(p)),unique(pts(q))).view('<f4').reshape(-1,3)
 x,y,z=v.T
 r=np.hypot(x-66.875,np.maximum(0,z-11.4))
 print('Minimum arch radius',r.min(),'minimum Z on grille',z[x<33.65].min())
 assert r.min()>17.35 and z[x<33.65].min()>18.1
 assert z.max()<33 and abs(y).min()>35 and x.max()<56
print(len(a)-len(i),'original triangle records retained')
