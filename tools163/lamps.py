from build import *
# Audit the four triangles found by the broad below-lamp filter.
for name in ['V162','V163']:
 p=pts(records('out/'+name+'-shell.stl'))
 x,y,z=p.transpose(2,0,1)
 lamp=p[((x<-109.5)&(abs(y)>18)&(z>4.75)&(z<9.25)).any(1)]
 rotor=p[((x<-88)&(np.hypot(y,z-17.9)<np.where(x>=-93.3,11.25,8.25))).any(1)]
 def keys(a):
  q=np.lexsort((a[:,:,2],a[:,:,1],a[:,:,0]),axis=1)[:,0]
  return np.sort(a[np.arange(len(a))[:,None],(q[:,None]+np.arange(3))%3].reshape(-1,9).view('V36').ravel())
 if name=='V162': a,b=keys(lamp),keys(rotor)
 else:
  print('Headlamp and turbine triangle sets unchanged',np.array_equal(a,keys(lamp)),np.array_equal(b,keys(rotor)),len(a),len(b))
  assert np.array_equal(a,keys(lamp)) and np.array_equal(b,keys(rotor))
p=pts(records(src))
x,y,z=p.transpose(2,0,1)
p=p[((x<-109.6)&(abs(y)>18)&(z<9.25)).any(1)]
q=reshape(p)
print('Highest Z of changed triangles in lower bumper filter',p[(q!=p).any((1,2)),:,2].max())
