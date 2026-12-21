"""Dual-material wheels. Run from repository root after generating V29/V30 tires."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import numpy as np
import lib3mf as mf

out=Path('print/h2d')
out.mkdir(exist_ok=True,parents=True)
dtype=np.dtype('3f4,(3,3)f4,u2')
def load(path):
    return np.fromfile(path,dtype=dtype,offset=84)['f1'].copy()

def radii(a):
    return np.linalg.norm(a[...,:2],axis=-1)

def ring(tri,z,r):
    v=np.unique(tri.reshape(-1,3),axis=0)
    v=v[(abs(v[:,2]-z)<1e-5)&(abs(radii(v)-r)<1e-4)]
    angle=np.arctan2(v[:,1],v[:,0])%(2*np.pi)
    assert len(v)>100
    return v[angle.argsort()]

def face(inner,outer):
    # Walk both polygons counterclockwise, preserving all boundary vertices.
    def wrap(v):
        a=np.arctan2(v[:,1],v[:,0])%(2*np.pi)
        return np.vstack([v,v[0]]),np.r_[a,a[0]+2*np.pi,np.inf]
    i=j=0
    u,a=wrap(inner)
    v,b=wrap(outer)
    while i<len(inner) or j<len(outer):
        if a[i+1]<b[j+1]:
            yield [u[i],v[j],u[i+1]]
            i+=1
        else:
            yield [u[i],v[j],v[j+1]]
            j+=1

rim=load('print/hex-b/rim-x4.stl')
# Mirror the exact flange, barrel and all six key surfaces into the tire.
skin=rim[(radii(rim)>8.8).all(1)]
assert abs(radii(skin).min()-9.05)<.001
def tire(path,diameter):
    raw=load(path)
    outside=raw[(radii(raw)>10).all(1)]
    assert abs(radii(outside).max()*2-diameter)<.001
    surfaces=[outside,skin[:,::-1]]
    for z in [0,16]:
        end=np.array(list(face(ring(rim,z,9.25),ring(raw,z,diameter/2-.9))))
        surfaces.append(end if z else end[:,::-1])
    return np.concatenate(surfaces)

front=tire('build/m30/front-tire.stl',26)
rear=tire('build/m29/tire.stl',30.25)
wrapper=mf.get_wrapper()
identity=wrapper.GetIdentityTransform()

def indexed(tri):
    points,ids=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
    return points,ids.reshape(-1,3)

def stl(tri):
    data=np.zeros(len(tri),dtype=dtype)
    data['f1']=tri
    normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    areas=np.linalg.norm(normals,axis=1)
    assert areas.min()>1e-9
    data['f0']=normals/areas[:,None]
    return bytes(80)+len(tri).to_bytes(4,'little')+data.tobytes()

def make(name,layout,archive):
    model=wrapper.CreateModel()
    materials=model.AddBaseMaterialGroup()
    group=model.AddComponentsObject()
    group.SetName(name)
    meshes=[]
    for label,color,is_tire in [('Rim - PETG',(163,173,190),False),('Tire - TPU',(35,38,43),True)]:
        tri=np.concatenate([(t if is_tire else rim)+np.array([x,y,0],np.float32) for t,x,y in layout])
        assert tri[:,:,2].min()>=-1e-5 and abs(tri[:,:,2].max()-16)<1e-5
        v,f=indexed(tri)
        mesh=model.AddMeshObject()
        mesh.SetName(label)
        mesh.SetGeometry([mf.Position(tuple(p)) for p in v],[mf.Triangle(tuple(t)) for t in f])
        assert mesh.IsManifoldAndOriented() and mesh.IsValid()
        mat=materials.AddMaterial(label,mf.Color(*color,255))
        mesh.SetObjectLevelProperty(materials.GetResourceID(),mat)
        group.AddComponent(mesh,identity)
        archive.writestr(name+'/'+label.replace(' - ','-')+'.stl',stl(tri))
        meshes.append((v,f))
    model.AddBuildItem(group,identity)
    path=str(out/(name+'.3mf'))
    model.QueryWriter('3mf').WriteToFile(path)
    check=wrapper.CreateModel()
    reader=check.QueryReader('3mf')
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(path)
    items=check.GetBuildItems()
    assert items.MoveNext()
    obj=items.GetCurrent().GetObjectResource()
    assert obj.IsComponentsObject() and obj.GetComponentCount()==2 and not items.MoveNext()
    for k,(v,f) in enumerate(meshes):
        m=obj.GetComponent(k).GetObjectResource()
        assert m.IsManifoldAndOriented() and m.IsValid()
        assert np.array_equal([tuple(t.Indices) for t in m.GetTriangleIndices()],f)
        assert np.allclose([tuple(p.Coordinates) for p in m.GetVertices()],v,atol=2e-5,rtol=0)
    print(name,'one build item, two closed oriented meshes',*[len(f) for _,f in meshes],flush=True)

if __name__=='__main__':
    with ZipFile(out/'Aligned-STLs.zip','w',ZIP_DEFLATED) as archive:
        make('Front-26mm',[(front,0,0)],archive)
        make('Rear-30.25mm',[(rear,0,0)],archive)
        make('All-4-Wheels',[(front,-19,19),(front,19,19),(rear,-19,-19),(rear,19,-19)],archive)
        archive.write(out/'PRINT.md','PRINT.md')
    with ZipFile(out/'Aligned-STLs.zip') as z:
        assert z.testzip() is None and len(z.namelist())==7
        for name in ['Front-26mm','Rear-30.25mm','All-4-Wheels']:
            a,b=[np.frombuffer(z.read(name+'/'+part+'.stl'),dtype=dtype,offset=84)['f1']
                 for part in ['Rim-PETG','Tire-TPU']]
            for t in [a,b]:
                assert np.einsum('ij,ij->',t[:,0],np.cross(t[:,1],t[:,2]))>0
            for x,y in ([(0,0)] if name!='All-4-Wheels' else [(-19,19),(19,19),(-19,-19),(19,-19)]):
                shift=np.array([x,y,0],np.float32)
                def local(t):
                    return t[(abs(t[:,0,:2]-shift[:2])<16).all(1)]
                assert np.array_equal(local(a),rim+shift)
                tire_type=front if y>0 or name.startswith('Front') else rear
                assert np.array_equal(local(b),tire_type+shift)
                patch=local(b)[(radii(local(b)-shift)<10).all(1)]
                assert np.array_equal(patch[:,::-1],skin+shift)
            print(name,'aligned STL pair and shared boundary verified')
