"""Run with python tools175/build.py Batmobile-V174-Complete.zip. Requires numpy, trimesh, scipy, manifold3d."""
from pathlib import Path
import io,zipfile,sys,hashlib,re
import numpy as np,trimesh as tm
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path(sys.argv[1])
assert sha(src.read_bytes())=='13e7a2d636323694696631e6cf6acbfb56a33862a99820a127d10e0604894797'
f=zipfile.ZipFile(src)
out=Path('V175')
out.mkdir(exist_ok=False)
def get(s):
    name,=[n for n in f.namelist() if n.endswith(s)]
    return f.read(name)
def read(b):
    return tm.load(io.BytesIO(b),file_type='stl')
def narrow(z,rim):
    # Preserve both bead sections. Only the barrel and key zone contract.
    # On the rim all vertices above 11 belong to the bowl or outer bead.
    d=np.clip((z-1.85)/12.30,0,1)*2
    if rim: d=np.where(z>11,2,d)
    return np.maximum(z-d,0.)
def validate(m,rim,num):
    assert m.is_volume and m.body_count==num
    assert abs(m.extents[2]-(14 if rim else 14.72))<1e-4
def mesh(b,rim,count=1):
    m=read(b)
    m.vertices[:,2]=narrow(m.vertices[:,2],rim)
    m=read(m.export(file_type='stl'))
    validate(m,rim,count)
    return m
def overlap(a,b):
    return abs(tm.boolean.intersection([a,b],engine='manifold').volume)
def project(name,count,output):
    z=zipfile.ZipFile(io.BytesIO(get(name)))
    with zipfile.ZipFile(out/output,'w',zipfile.ZIP_DEFLATED) as new:
        for path in z.namelist():
            b=z.read(path)
            if path.endswith('.model'):
                parts=b.split(b'</object>')
                assert len(parts)==4 and b'Rim' in parts[0] and b'Tire' in parts[1]
                for i in range(2):
                    p=parts[i]
                    zs=np.array(re.findall(rb' z="([^"]+)"',p),float)
                    vals=iter(narrow(zs,i==0))
                    parts[i]=re.sub(rb' z="[^"]+"',lambda _:b' z="%.10g"'%next(vals),p)
                b=b'</object>'.join(parts)
            new.writestr(path,b)
    with zipfile.ZipFile(out/output) as z:
        b=z.read('3D/3dmodel.model')
        for i,p in enumerate(b.split(b'</object>')[:2]):
            v=np.array(re.findall(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',p),float)
            t=np.array(re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',p),int)
            m=tm.Trimesh(v,t,process=False)
            validate(m,i==0,count)
            assert np.isclose(m.bounds[0,2],0)
            if i==0: rims=m
            else:
                vol=overlap(rims,m)
                print(output,'PETG/TPU overlap mm3',vol,flush=True)
                assert vol<0.001
rim=mesh(get('4x Concave 10-spoke rim PETG.stl'),True)
rim.export(out/'4x-Rim-PETG.stl')
for end,od,L in [('Front',26,76),('Rear',30.25,86)]:
    tire=mesh(get(f'2x {end} tire {od}mm TPU.stl'),False)
    assert abs(tire.extents[0]-od)<.001
    tire.export(out/f'2x-{end}-TPU.stl')
    axle=read(get(f'1x {end} axle {L}mm.stl'))
    x,y,z=axle.vertices.T.copy()
    axle.vertices=np.column_stack([y,z-2,x-L+10])
    vol=overlap(axle,rim)
    print(end,'axle/rim overlap mm3',vol,flush=True)
    assert vol<.001
    project(f'2x {end} {od}mm.3mf',1,f'V175-{end}-single.3mf')
project('1x Full set.3mf',4,'V175-H2D-Wheels.3mf')
(out/'README.md').write_bytes(Path(__file__).with_name('README.md').read_bytes())
files=sorted(out.iterdir())
(out/'SHA256SUMS').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in files))
with zipfile.ZipFile('Batmobile-V175-Wheels.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(out.iterdir()):z.write(p,p.name)
with zipfile.ZipFile('Batmobile-V175-Wheels.zip') as z:
    assert z.testzip() is None
    for p in files: assert z.read(p.name)==p.read_bytes()
# Compare the inner side plane against sampled vertices within the tire radius.
p=np.frombuffer(get('1x Body shell.stl'),np.uint8,offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3)
for a,b,c,r in [(-72.12,28,8,13),(66.88,33,10.125,15.125)]:
    for s in [-1,1]:
        x,y,z=p[(abs(p[:,0]-a)<r+4)&(s*p[:,1]>b-4)].T
        for d in [0,.2]:
            gap=b-d-(y*s)[np.hypot(x-a,z-c-d)<=r].max()
            assert gap>2.65
            print(a,s,d,'sampled side gap mm',gap)
