"""Conservative offset probes. A passing contact probe is not proof of torque capacity."""
exec(open('cad/drive101/mesh.py').read().split('dz=0')[0])
for dx,dy,dz in [(-.20,-.37,0),(-.20,-.20,0),(0,-.37,0),(.45,.37,0),(.125,0,.37),(.125,0,-.37),(.125,0,0)]:
 center=-dz*10.4
 vals=[sum(overlaps(i*360/(7*104),dy,center+p) for i in range(104)) for p in [0,-8,8]]
 print(dx,dy,dz,center,vals,flush=True)
 assert vals==[0,104,104]
