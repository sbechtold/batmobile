"""Run from repository root with numpy, trimesh and manifold3d installed."""
from pathlib import Path
import io, lzma, hashlib, zipfile, tempfile
import numpy as np
import trimesh as tm
import manifold3d as md

out = Path(__file__).resolve().parent
def read(data):
    m = tm.load(io.BytesIO(data), file_type='stl')
    assert m.is_volume and m.is_watertight
    return m

def solid(m):
    s = md.Manifold(md.Mesh64(np.round(m.vertices, 5), m.faces.astype('uint64')))
    assert s.status() == md.Error.NoError and not s.is_empty()
    return s

def mesh_xml(i, name, m):
    vertices = ''.join('<vertex x="%.10g" y="%.10g" z="%.10g"/>' % tuple(v) for v in m.vertices)
    faces = ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
    return (f'<object id="{i}" type="model" name="{name}"><mesh><vertices>{vertices}</vertices>'
            f'<triangles>{faces}</triangles></mesh></object>')

def archive(path, entries):
    with zipfile.ZipFile(path, 'w') as z:
        for key, data in entries.items():
            z.writestr(zipfile.ZipInfo(key), data, zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as z:
        assert set(z.namelist()) == set(entries)
        for key, data in entries.items():
            assert z.read(key) == data

rim, front, rear = [read(lzma.open(f'{p}.stl.xz').read()) for p in
                    ('tools118/V118-rim-x4','tools122/V122-front-aligned','tools122/V122-rear-aligned')]
for tire, diameter in [(front,26), (rear,30.25)]:
    assert np.allclose(tire.extents,[diameter,diameter,16.72],atol=.001)
    clash = abs((solid(rim) ^ solid(tire)).volume())
    print(diameter, 'overlap mm3', clash, flush=True)
    assert clash < .001

with tempfile.TemporaryDirectory() as d:
    files = {}
    for name, parts in [('Rims-PETG',[rim]*4), ('Tires-TPU',[front,front,rear,rear])]:
        layout = tm.util.concatenate([m.copy().apply_translation([x,y,0]) for m,(x,y) in
                                      zip(parts,[(-20,-20),(20,-20),(-20,20),(20,20)])])
        data = layout.export(file_type='stl')
        check = read(data)
        assert check.body_count == 4 and check.bounds[0,2] == 0
        files[name+'.stl'] = data
    model = Path(d)/'H2D-Wheels.3mf'
    objects = ''.join(mesh_xml(i, k[:-4], read(v)) for i,(k,v) in enumerate(files.items(),1))
    archive(model, {
        '[Content_Types].xml': b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>',
        '_rels/.rels': b'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>',
        '3D/3dmodel.model': ('<model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+objects+
            '<object id="3" type="model" name="H2D Wheels"><components><component objectid="1"/><component objectid="2"/></components></object></resources><build><item objectid="3" transform="1 0 0 0 1 0 0 0 1 128 128 0"/></build></model>').encode()
    })
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(model) as z:
        root = ET.fromstring(z.read("3D/3dmodel.model"))
    meshes = root.findall(".//{*}mesh")
    assert len(meshes) == 2
    for mesh, data in zip(meshes,files.values()):
        ref = read(data)
        vertices = [[float(v.get(k)) for k in "xyz"] for v in mesh[0]]
        faces = [[int(f.get(k)) for k in ("v1","v2","v3")] for f in mesh[1]]
        assert np.array_equal(np.array(vertices,dtype=np.float32),ref.vertices)
        assert np.array_equal(faces,ref.faces)
        print(len(faces),ref.bounds,flush=True)
    files["PRINT.md"] = (out/"PRINT.md").read_bytes()
    stls = Path(d)/'H2D-Aligned-STLs.zip'
    archive(stls,files)
    hashes = []
    for p in [model,stls]:
        data = p.read_bytes()
        (out/p.name).write_bytes(data)
        hashes.append(hashlib.sha256(data).hexdigest()+'  '+p.name)
    (out/'SHA256SUMS').write_text('\n'.join(hashes)+'\n')
