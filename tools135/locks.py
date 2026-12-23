from records import *
a,b,i,j=compare()
def unique(v):
 return np.unique(v.copy().reshape(-1,3).view('V12'))
for p,q in [(a[i],b[j]),(b[j],a[i])]:
 delta=np.setdiff1d(unique(pts(p)),unique(pts(q))).view('<f4').reshape(-1,3)
 x,y,z=delta.T
 y=abs(y)
 r=np.hypot(x-66.875,np.maximum(0,z-11.4))
 print('Minimum arch radius',r.min(),'minimum lateral position behind X99',y[x>99].min())
 print('Highest point behind X90',z[x>90].max(),'lowest on grille face',z[(x<33.65)].min())
 assert r.min()>17.25 and y.min()>41.6
 assert x.max()<103.1 and y[x>99].min()>43 and z[x<33.65].min()>18.35
 assert z.max()<34.5 and np.all((x<=90)|(z<24)|(y>43.5)) and np.all((x<=85)|(z<29)|(y>43.5))
for p in [a[i],b[j]]:
 x,y,z=pts(p).transpose(2,0,1)
 assert x.max()<104 and abs(y).min()>40.5 and z.max()<35.2
print(len(a)-len(i),'V134 face records preserved. Wheel opening, vent slots, lamp hardware and upper body protected.')
