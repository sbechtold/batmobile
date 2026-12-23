from mesh import *
dst=dest/'Wheel-options';dst.mkdir(exist_ok=True)
with zipfile.ZipFile(dst/'Aligned-STLs.zip','w',zipfile.ZIP_DEFLATED) as aligned:
 for folder in ['Front-26mm','Rear-30.25mm','All-4-Wheels']:
  k=folder+'/Tire-TPU.stl';r=folder+'/Rim-PETG.stl'
  old=load(z.read(k));rim=load(z.read(r))
  parts=[]
  for b in old.split():
   name='front' if b.extents[0]<28 else 'rear'
   parts.append(t.load(dest/('V121-'+name+'-aligned.stl')).apply_translation([*b.bounds.mean(0)[:2],0]))
  tire=load(t.util.concatenate(parts).export(file_type='stl'))
  def solid(m):return md.Manifold(md.Mesh64(np.round(m.vertices,5),np.asarray(m.faces,dtype="uint64")))
  clash=abs((solid(tire)^solid(rim)).volume())
  print(folder,tire.is_volume,tire.body_count,'overlap mm3',clash,flush=True)
  assert tire.is_volume and tire.body_count==len(parts) and clash<.001
  aligned.writestr(r,z.read(r));aligned.writestr(k,tire.export(file_type='stl'))
  file=folder+'.3mf'
  with zipfile.ZipFile(src/file) as old3,zipfile.ZipFile(dst/file,'w',zipfile.ZIP_DEFLATED) as w:
   for n in old3.namelist():
    data=old3.read(n)
    if n=='3D/3dmodel.model':
     sub='<vertices>'+''.join('<vertex x="%.10g" y="%.10g" z="%.10g"/>\n'%tuple(p) for p in tire.vertices)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q) for q in tire.faces)+'</triangles>'
     txt=data.decode();matches=list(re.finditer('<vertices>.*?</triangles>',txt,re.S));assert len(matches)==2
     a,b=matches[1].span()
     data=(txt[:a]+sub+txt[b:]).encode()
    w.writestr(n,data)
  scene=t.load(dst/file)
  assert len(scene.geometry)==2
  for obj,ref in zip(scene.geometry.values(),[rim,tire]):
   assert obj.is_volume and abs(obj.volume-ref.volume)<.001 and len(obj.faces)==len(ref.faces)
  print('3MF mesh volumes and triangle counts verified',flush=True)
