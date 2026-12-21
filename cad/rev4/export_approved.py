import bpy,bmesh,struct,json,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P.parent/'rev4-input/batmobile-v3-exterior.blend'))
dg=bpy.context.evaluated_depsgraph_get()
D=P/'work'/'components';D.mkdir(parents=True,exist_ok=True)
records=[]
for cn in ['SUBDIVISION BODY CONTROL CAGES','DETAIL GEOMETRY']:
 for i,o in enumerate(bpy.data.collections[cn].objects):
  if o.type not in ['MESH','CURVE'] or o.hide_render:continue
  ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev,depsgraph=dg)
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.transform(bm,matrix=ev.matrix_world,verts=list(bm.verts))
  # Remove isolated temporary vertices from projected glazing and weld coincident ends.
  bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_edges],context='VERTS')
  bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0001)
  edges=[e for e in bm.edges if e.is_boundary];initial=len(edges)
  if edges:
   if 'bellmouth' in o.name.lower() or 'nozzle fairing' in o.name.lower():
    bmesh.ops.bridge_loops(bm,edges=edges,use_pairs=True)
   else:bmesh.ops.holes_fill(bm,edges=edges,sides=0)
  bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
  bmesh.ops.triangulate(bm,faces=list(bm.faces))
  bad=sum(1 for e in bm.edges if not e.is_manifold)
  name=('core' if cn.startswith('SUB') else 'detail')+str(i).zfill(3)
  # STL is world coordinate, in mm.
  with (D/(name+'.stl')).open('wb') as f:
   f.write(b'Approved exterior evaluated mesh'.ljust(80,b'\0'));f.write(struct.pack('<I',len(bm.faces)))
   for face in bm.faces:
    f.write(struct.pack('<12fH',*face.normal,*[q for v in face.verts for q in v.co],0))
  rec=dict(name=o.name,file=name+'.stl',role='core' if cn.startswith('SUB') else 'detail',faces=len(bm.faces),initial_boundary=initial,nonmanifold=bad,bounds=[[min(v.co[j] for v in bm.verts) for j in range(3)],[max(v.co[j] for v in bm.verts) for j in range(3)]])
  records.append(rec);bm.free();bpy.data.meshes.remove(me)
(P/'work'/'components.json').write_text(json.dumps(records,indent=2))
print('components',len(records),'problematic',[(a['name'],a['initial_boundary'],a['nonmanifold']) for a in records if a['nonmanifold']])
