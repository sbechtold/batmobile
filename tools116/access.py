from shell import *
def assess(v):
 t0=t.load(O/('V%d-shell.stl'%v));m=M(t0)
 def h(x,y):return m.ray_cast((x,y,-1),(x,y,60))
 hits=[h(x,y) for x in np.arange(-67.033,82.99,.3) for y in np.arange(.061,34.55,.3)]
 roof=np.array([a[-1].distance if a else 0 for a in hits])
 print(v,'volume cc',t0.volume/1000,'vertical traces',len(hits),'upper void behind material',sum(len(a)>2 for a in hits),flush=True)
 for x,y in [(-95,23),(21,21),(91,23)]:
  for sign in [-1,1]:
   assert abs(h(x,y*sign)[0].distance*61-10.18)<.01
 print('Six socket depths passed. Checking column at X21')
 for z in range(4,33):
  for dr in [-1,1]:
   u=m.ray_cast((21,0,z),(21,dr*30,z))[0].distance*30
   if v==116:assert abs(u-17.5)<.001
 for path in O.glob('model113-*.stl'):assert abs((m^M(t.load(path)).translate((0,0,-5))).volume())<.0001
 print('V113 wire routes, snap and terminals clear')
 print('Middle columns at X21 sampled at 1 mm height increments from Z4 to Z32')
 return roof
print('Max sampled exterior roof change mm',max(abs(assess(115)-assess(116)))*61)
