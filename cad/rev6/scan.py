from validate import *
for n,xx in [('motor',range(-42,-13)),('battery',range(0,45))]:
 f=P/'out'/f'{n}-screw-down-strap-assembly.stl'
 a=raster(f); 
 print(n,[(v,round((np.roll(a,round(v/H),axis=2)&s).sum()*H**3,2)) for v in xx],flush=True)
