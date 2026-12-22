import json,pathlib
P=pathlib.Path('b')
def load(cat,n):
 path=next((P/cat).rglob(n+'.json'))
 d=json.loads(path.read_text())
 a=load(cat,d.pop('inherits')) if 'inherits' in d else {}
 for x in d.pop('include',[]):a.update(load(cat,x))
 a.update(d)
 return a
for k,n in [('machine','Bambu Lab H2D 0.4 nozzle'),('process','0.12mm Fine @BBL H2D'),('filament','Generic PETG @BBL H2D')]:
 a=load(k,n)
 print(k,len(a),str(a.get('machine_start_gcode'))[:40],a.get('layer_height'),a.get('filament_type'))
 json.dump(a,open(k+'.json','w'))
