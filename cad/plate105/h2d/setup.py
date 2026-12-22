import json,zipfile,re,math
opts=dict(layer_height='0.1',initial_layer_print_height='0.1',wall_loops='4',wall_generator='arachne',sparse_infill_density='100%',sparse_infill_pattern='zig-zag',curr_bed_type='Textured PEI Plate',enable_support='1',support_type='normal(manual)',support_on_build_plate_only='1',support_object_xy_distance='0.35',support_top_z_distance='0.2',support_interface_top_layers='3',support_interface_spacing='0.3',support_base_pattern_spacing='1.5',brim_type='no_brim',enable_prime_tower='0',outer_wall_speed='22',inner_wall_speed='35',initial_layer_speed='18',initial_layer_infill_speed='20',internal_solid_infill_speed='45',top_surface_speed='25',small_perimeter_speed='20',support_interface_speed='30',support_speed='45')
with zipfile.ZipFile('base.3mf') as src,zipfile.ZipFile('H2D-PETG-V102-V105.3mf','w',zipfile.ZIP_DEFLATED) as dst:
 for n in src.namelist():
  d=src.read(n)
  if n=='Metadata/model_settings.config':
   items=''.join(f'<model_instance><metadata key="object_id" value="{i}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{100+i}"/></model_instance>' for i in (2,4,6,8))
   d=d.replace(b'</plate>',items.encode()+b'</plate>')
  if n=='Metadata/project_settings.config':
   c=json.loads(d)
   c.update(extruder_nozzle_stats=['Standard#1','Standard#1'],extruder_nozzle_count=['1','1'],extruder_nozzle_diameter=['0.4','0.4'],extruder_nozzle_volume_type=['Standard','Standard'],nozzle_volume_type=['Standard','Standard'])
   for k,v in opts.items():
    if k not in c:print('missing',k);continue
    c[k]=[v]*len(c[k]) if isinstance(c[k],list) else v
   c['different_settings_to_system'][0]=';'.join(sorted(set(opts)&set(c)-{'curr_bed_type'}))
   d=json.dumps(c,indent=4).encode()
  if n=='3D/Objects/object_1.model':
   pts=[tuple(map(float,v)) for v in re.findall(rb'<vertex x="(.*?)" y="(.*?)" z="(.*?)"',d)]
   def mark(m):
    t=[pts[int(i)] for i in m.groups()]
    if all(abs(z+9.885-8.47)<.0001 for x,y,z in t):
     return m[0][:-2]+b' paint_supports="4"/>'
    return m[0]
   d=re.sub(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>',mark,d)
   print('painted',d.count(b'paint_supports'))
  dst.writestr(n,d)
