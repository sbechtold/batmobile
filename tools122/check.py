from mesh import *
shell=M(t.load(O/'V116-shell.stl')).translate((0,0,5))
ch=M(t.load(O/'V113-chassis.stl')).translate((0,0,5))
for n,x,r,y in [('front',-72.12,13,26),('rear',66.88,15.125,31)]:
 tire=t.load(dest/('V122-'+n+'-aligned.stl'))
 assert np.linalg.norm(tire.vertices[:,:2],axis=1).max()<r+.0001
 for sign in [-1,1]:
  for e in [0,.1,.2,.3,.4,.5]:
   sweep=md.Manifold.cylinder(16.72+2*e,(r+e)/np.cos(np.pi/360),quality=360).rotate((-90*sign,0,0)).translate((x,sign*(y-e),r))
   clash=abs((sweep^shell).volume())
   print(n,sign,'extra mm',e,'shell intersection',round(clash,5),flush=True)
   if e==0:
    print('actual tire vs chassis',abs((M(tire).rotate((-90*sign,0,0)).translate((x,sign*y,r))^ch).volume()),flush=True)
   if clash>.0001:break
