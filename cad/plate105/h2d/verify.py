import re,json,collections,math,hashlib,zipfile
r=json.load(open('result.json'))
assert r['return_code']==0 and r['wall_loops']==4 and r['sparse_infill_density']==100 and not r['sliced_plates'][0]['warning_message']
f=zipfile.ZipFile('H2D-PETG-V102-V105.3mf')
assert not f.testzip() and not any(n.endswith('.gcode') for n in f.namelist())
print('Project SHA256',hashlib.sha256(open(f.filename,'rb').read()).hexdigest())
print('Estimate seconds',int(r['sliced_plates'][0]['total_predication']))
feat='';obj=None;z=0
walls=collections.defaultdict(set)
support=[]
for l in open('test.gcode'):
 if l.startswith('; FEATURE: '):feat=l.split(': ')[1].strip()
 if l.startswith('; Z_HEIGHT: '):z=float(l.split(': ')[1])
 if l.startswith('; start printing object'):obj=int(l.split(': ')[1])
 if l.startswith('; stop printing object'):obj=None
 if z and l.startswith(('G1 ','G2 ','G3 ')) and ' E' in l and (' X' in l or ' Y' in l):
  if feat.startswith('Support'):
   support.append((obj,z,l.strip()))
  if feat in ('Outer wall','Inner wall') and obj:walls[obj].add(z)
print('wall layers by object',[(i,len(v),min(v),max(v)) for i,v in walls.items()])
print('Support labels',collections.Counter(o for o,z,l in support))
print('Support maximum Z',max(z for o,z,l in support))
for k in 'XY':
 v=[float(m[1]) for o,z,l in support if (m:=re.search(k+r'([0-9.]+)',l))]
 print(k,min(v),max(v))
assert all(o==102 for o,z,l in support) and support
assert len(walls)==4 and all(min(w)==.1 for w in walls.values())
g=open('test.gcode').read()
for item in ['printer_settings_id = Bambu Lab H2D 0.4 nozzle','filament_type = PETG','curr_bed_type = Textured PEI Plate','wall_generator = arachne','layer_height = 0.1','support_type = normal(manual)','support_on_build_plate_only = 1','outer_wall_speed = 22,22','initial_layer_print_height = 0.1']:
 assert '; '+item+'\n' in g
 print(item)
