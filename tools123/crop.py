from parts123 import *
for v,n in [(113,'old'),(123,'new')]:
 m=(part('V%d-hatch'%v)^box(-35.8,-18.68,5,24,-1,5)).to_mesh64()
 t.Trimesh(m.vert_properties[:,:3],m.tri_verts).export('out123/'+n+'.stl')
