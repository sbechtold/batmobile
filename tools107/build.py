import numpy as np, trimesh as t, manifold3d as md, lzma,io,hashlib
from pathlib import Path
D=Path('release/STL')
O=Path('out');O.mkdir(exist_ok=True)
def M(t0):
 m=md.Manifold(md.Mesh64(np.round(t0.vertices,5) if len(t0.faces)<50000 else np.asarray(t0.vertices),np.asarray(t0.faces,dtype='uint64')))
 assert m.status()==md.Error.NoError
 return m
def box(a,b,c,d,e,f):return md.Manifold.cube((b-a,d-c,f-e)).translate((a,c,e))
def cyl(x,y,z,h,r):return md.Manifold.cylinder(h,r,quality=80).translate((x,y,z))
def pair(o):return o+o.mirror((0,1,0))
def save(o,name):
 m=o.to_mesh64();a=t.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
 p=O/(name+'.stl');a.export(p);a=t.load(p)
 print(name,len(a.faces),a.is_volume,a.body_count,a.area_faces.min(),round(a.volume,2),flush=True)
 assert a.is_volume and a.body_count==1 and a.area_faces.min()>0
def socket(x,y):return cyl(x,y,3.4,3.55,1.63)+cyl(x,y,3.4,5.78,1.195)
def clearance(x,y):return cyl(x,y,-1,3.1,2.15)+cyl(x,y,-1,5,1.15)
def build():
 c=M(t.load(D/'chassis-bed.stl'))
 # Opening with two integral recessed screw stations. Former end stops removed.
 x=-27.24
 c=c-box(-55.3,1,-11,11,3.5,9)
 c=c+pair(box(x-5,x+5,13.4,20.59,3.3,10.5))
 c=c-box(-54.45,3.45,-13.57,13.57,-1,12)-pair(box(x-3.9,x+3.9,13,20,-1,3.5))
 c=c-pair(socket(x,16.8))-pair(clearance(21,21))
 # longitudinal channels with staggered top retaining fingers
 rail=box(-47,2,20.59,25,3.3,4.9)+box(-47,2,23.8,25,4.7,10.6)
 for a,b in [(-39.75,-32.23),(-22.25,-14.73),(-7.75,2)]:rail+=box(a,b,19.4,20.59,3.4,10.6)
 for a in [-45,-31,-13]:
  rail+=box(a,a+3,22.05,24,9.3,10.6)
 for a in [-37,-20,-6]:
  rail+=box(a,a+3,20,22.35,9.3,10.6)
 c+=pair(rail)
 c+=box(-55.95,-54.45,-10,10,3.4,8)
 save(c,'V107-chassis')
 h=box(-54.15,3.15,-13.3,13.3,0,3.5)+pair(box(x-3.6,x+3.6,13,19.7,0,3.5))
 h=h-pair(clearance(x,16.8))-cyl(-49,0,-1,6,2.4)
 save(h,'V107-hatch')
 print('hatch clash', (c^h).volume())
 s=M(t.load(io.BytesIO(lzma.decompress((D/'Batmobile-V98-shell.stl.xz').read_bytes())),file_type='stl'))
 # Flared lower cavity with 45 degree return at roof
 pocket=(box(-51,43,-28,28,3.5,17)+box(-45,37,-22,22,22,23)).hull()
 boss=box(17,25,17.5,29,3.5,18)
 boss=(boss+box(17,25,22,27,18,22.5)).hull()
 new=(s-pocket)+pair(boss)
 new=new-pair(socket(21,21))
 print('net cc saved',(s.volume()-new.volume())/1000,'added outside cavity',((new-s)-pair(boss)).volume(),flush=True)
 print('shell vs chassis',(new^c).volume(),flush=True)
 save(new,'V107-shell')
if __name__=='__main__':build()
