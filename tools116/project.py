from shell import *
import zipfile,json,re,xml.etree.ElementTree as E
src=zipfile.ZipFile('release/H2D-PETG-V106.3mf')
a=t.load(O/'V116-shell.stl')
p=O/'H2D-V116-Access.3mf'
def get(n):return src.read(n).decode()
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as f:
 for n in ['[Content_Types].xml','_rels/.rels']: f.writestr(n,src.read(n))
 n='3D/_rels/3dmodel.model.rels'
 f.writestr(n,'\n'.join(l for l in get(n).splitlines() if 'Target=' not in l or 'object_1.model' in l))
 n='3D/3dmodel.model'
 a0=get(n)
 a0=re.sub('  <object id="[468]".*?</object>','',a0,flags=re.S)
 a0='\n'.join(l for l in a0.splitlines() if '<item' not in l or 'objectid="2"' in l)
 f.writestr(n,a0.replace('115.104026 115 9.88500023','175 160 0'))
 n='3D/Objects/object_1.model'
 with f.open(n,'w') as stream:
  stream.write((get(n).split('<vertices>')[0]+'<vertices>\n').encode())
  def rows(data,fmt):
   for i in range(0,len(data),20000):stream.write(''.join(fmt%tuple(q) for q in data[i:i+20000]).encode())
  rows(a.vertices,'<vertex x="%.10g" y="%.10g" z="%.10g"/>\n')
  stream.write(b'</vertices><triangles>\n')
  rows(a.faces,'<triangle v1="%d" v2="%d" v3="%d"/>\n')
  stream.write(b'</triangles></mesh></object></resources></model>')
 n='Metadata/model_settings.config'
 root=E.fromstring(get(n))
 for ob in root.findall('object')[1:]:root.remove(ob)
 plate=root.find('plate')
 for ob in plate.findall('model_instance')[1:]:plate.remove(ob)
 for node in root.iter():
  k=node.get('key','')
  if k in ['name','source_file']:node.set('value','V116-shell.stl')
  if k.startswith('source_offset'):node.set('value','0')
  if 'face_count' in node.attrib:node.set('face_count',str(len(a.faces)))
 f.writestr(n,E.tostring(root))
 n='Metadata/project_settings.config';c=json.loads(get(n))
 props=dict(wall_loops='3',layer_height='0.16',initial_layer_print_height='0.2',sparse_infill_density='8%',sparse_infill_pattern='gyroid',bottom_shell_layers='4',top_shell_layers='5',top_shell_thickness='0.8',support_type='tree(auto)',support_style='default',support_threshold_angle='32',support_on_build_plate_only='1',enable_support='1',support_top_z_distance='0.24',support_bottom_z_distance='0.24',support_interface_top_layers='2',support_interface_spacing='0.35',support_object_xy_distance='0.4',outer_wall_speed=['60']*7,inner_wall_speed=['100']*7,top_surface_speed=['50']*7)
 c.update(props)
 c['different_settings_to_system'][0]=';'.join(sorted(set(c['different_settings_to_system'][0].split(';'))|set(props)))
 f.writestr(n,json.dumps(c,indent=2))
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 for n in z.namelist():
  if 'project_settings' in n:assert json.loads(z.read(n))==c
  elif 'object_1.model' not in n:E.fromstring(z.read(n))
 mesh=z.read('3D/Objects/object_1.model')
 for tag,base in [(b'vertex',a.vertices),(b'triangle',a.faces)]:
  buf=b'\n'.join(line for line in mesh.splitlines() if line.startswith(b'<'+tag+b' '))
  nums=np.fromstring(re.sub(rb'[^0-9.e+\-]+',b' ',re.sub(rb'[a-z0-9]+="',b'',buf).replace(tag,b'')).decode(),sep=' ')
  assert np.array_equal(nums.reshape(-1,3).astype('f'),base.astype('f'))
 print('3MF mesh matches STL. ZIP integrity and project settings passed.')
