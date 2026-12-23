from records import *
a,b,i,j=compare()
for v in (pts(a[i]),pts(b[j])):
 x,y,z=v.transpose(2,0,1)
 u=((x-27.07)*1.25+abs(y)-40)/np.hypot(1.25,1)
 # Every changed triangle lies outboard of the slot mouths or outside their height range.
 print('Min local U on triangles at vent height',u[(z.max(1)>=1.17)&(z.min(1)<=17.64)].min())
 assert np.all((u.min(1)>7.78)|(z.min(1)>17.64)|(z.max(1)<1.17))
 assert abs(y).min()>43.6 and z.max()<34.1 and x.max()<93
print(len(a)-len(i),'unchanged original faces')
