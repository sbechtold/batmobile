"""Repack the two V115 exports. Run after tools115/package.py."""
import zipfile,io,hashlib,re,collections
from pathlib import Path
sha=lambda x:hashlib.sha256(x).hexdigest()
def load(name):
 with zipfile.ZipFile('Batmobile-V115-'+name+'.zip') as z:
  assert z.testzip() is None
  d={n[5:]:z.read(n) for n in z.namelist()}
  for l in d.pop('SHA256SUMS.txt').decode().splitlines():
   h,k=l.split('  ',1);assert sha(d[k])==h
  return d
c=load('Complete');s=load('Slicer-STLs')
with zipfile.ZipFile(io.BytesIO(c['Wheel-options/Aligned-STLs.zip'])) as a:
 for k in a.namelist():
  if k.endswith('.stl'):assert a.read(k)==s['Aligned-Wheels/'+k]
paths={
'V115-shell':'01 Body/1x Body shell',
'V113-chassis':'01 Body/1x Chassis',
'V113-box':'02 Power/1x Battery box',
'V113-hatch':'02 Power/1x Battery hatch',
'Batmobile-V96-switch-riser':'02 Power/1x Switch riser',
'motor-screw-down-strap':'02 Power/2x Motor strap',
'front-axle-76-x1':'03 Axles/1x Front axle 76mm',
'rear-axle-86-x1':'03 Axles/1x Rear axle 86mm',
'bearing-cap-x4':'03 Axles/4x Axle cap',
'compound-cover-x1':'04 Drive/1x Compound gear cover',
'V102-compound-7T':'04 Drive/1x Compound gear 11T-7T',
'V106-axle-14T':'04 Drive/1x Rear bevel gear 14T',
'V105-spring-seat':'04 Drive/2x Spring seat',
'V115-rim-x4':'05 Wheels/A - Snap on/4x Deep dish rim PETG',
'front-tire':'05 Wheels/A - Snap on/2x Front tire 26mm TPU',
'rear-tire':'05 Wheels/A - Snap on/2x Rear tire 30.25mm TPU',
'rear-drive-test':'06 Optional test/1x Rear drive test jig'}
sets={'All-4-Wheels':'1x Full set','Front-26mm':'2x Front 26mm','Rear-30.25mm':'2x Rear 30.25mm'}
common={}
for stem,key in paths.items():
 old='STL/'+stem+'.stl';assert s[old]==c[old]
 common[key+'.stl']=s[old]
for folder,name in sets.items():
 for part in ['Rim-PETG','Tire-TPU']:
  common['05 Wheels/B - Print together/'+name+'/'+name[3:]+' '+part+'.stl']=s['Aligned-Wheels/'+folder+'/'+part+'.stl']
assert len(common)==23
intro="""BATMOBILE   /   V115                                      PRINT CHECKLIST
========================================================================
All dimensions in mm. Import at 100%. The number before each filename is
the quantity for ONE car. Example: 4x Axle cap means print four copies.
The STL itself contains one cap. The full wheel set already contains four.

UPGRADING FROM V113?
Only the body shell and four rims changed. Reuse your tires, drivetrain,
battery parts and chassis. This version uses the original axle caps.
No MR106ZZ bearings or locking collars are required.

FIRST BUILD
Print groups 01 to 04, then choose ONE route in 05. Start with one wheel.
The rear drive test jig in 06 is optional and stays off the finished car.
Read 07 Guides before printing. Check supports, fit and screw grip in person.

"""
check=''
for i in range(1,5):
 group=[p for p in paths.values() if p.startswith('%02d'%i)]
 check+=group[0].split('/')[0].upper()+'\n'+''.join('  [ ] '+p.split('/')[-1]+'\n' for p in group)+'\n'
check+='''05 WHEELS   /   CHOOSE A OR B
  A   Snap on after printing separately
      [ ] 4x PETG rim    [ ] 2x front TPU tire    [ ] 2x rear TPU tire
  B   Print PETG and TPU together on the H2D
      [ ] Full set once     OR     [ ] Front twice and rear twice
      Select both STLs in the same folder together. Import as one object
      with two parts. Assign PETG to rims and TPU to tires. Keep alignment.
      Never mix the tires from A with the rims from B.

06 OPTIONAL TEST
  [ ] Rear drive jig for checking gear mesh before the full chassis print

07 GUIDES
  Open Build guide.txt for hardware, printing, assembly and test steps.
'''
extra='''
08 H2D   /   OPTIONAL SUBSTITUTIONS
  Shell project replaces only the shell in 01. Still print the chassis.
  Gear plate replaces both gears and two spring seats in 04. Still print
  the compound gear cover. The motor straps in 02 are separate.
  Wheel files replace all of 05. Choose the full set OR individual sizes.
  Verify nozzle, material and support settings. Slice before printing.

09 PICTURES   /   Installed views and before-and-after comparisons
10 ENGINEERING   /   CAD, Blender assembly, archived tools and check logs
  Only needed for editing or auditing. The shell is hidden in Blender.
'''
def section(title,body):
 return '\n\n'+title+'\n'+'='*len(title)+'\n\n'+body.strip()+'\n'
def txt(k):return c[k+'.md'].decode()
hw,assembly=txt('PRINT').split('## Assembly')
hw=hw.split('## Parts and hardware')[1].replace('Four M2×6 per battery and motor set thread into plastic.','Use four M2×6 for the battery box and four M2×6 for the two motor straps.').replace('Eight M2×8 for bearings','Eight M2×8 for the four axle caps').replace('motor-screw-down-strap.stl','the motor strap').replace('Wheel-options/PRINT.md','Section 5').replace('WIRING.md','section 6').replace('DRIVE.md','section 3')
assembly=assembly.split('See Checks/')[0].replace('DRIVE.md','section 3').replace('WIRING.md','section 6')
drive=txt('DRIVE').split('\n',1)[1].replace('SPRING.md','section 4').replace('Open H2D-PETG-V106.3mf as a project.','For the optional H2D gear plate in the full kit, open the gears and spring seats project.').replace('Print one 30 × 40 rear-drive-test','For an optional dry run, print the 30 × 40 rear drive jig')
spring=txt('SPRING').split('\n',1)[1].replace('V105-spring-seat.stl','the spring seat').replace('under CAD','in the full kit under 10 Engineering / CAD')
wheels=txt('Wheel-options/PRINT').split('\n',1)[1].replace('unzip Aligned-STLs.zip','use 05 Wheels / B - Print together').replace('All-4-Wheels.3mf','full-set 3MF').replace('Front-26mm.3mf','front 3MF').replace('Rear-30.25mm.3mf','rear 3MF')
wire=txt('WIRING').split('## Rebuild')[0].split('\n',1)[1].replace('The two H2D projects in the full kit cover the unchanged shell and drivetrain parts only.','The box, chassis and hatch use individual STLs.').replace('V113-box, V113-chassis and V113-hatch','the battery box, chassis and hatch')
shell=txt('V115').split('## Shell')[1].split('## Rebuild')[0].replace('H2D-V115-Access.3mf','the full kit shell project').replace('V115-rim-x4.stl','deep dish rim STL').replace('## Rim','Rim')
guide='BATMOBILE  /  V115 BUILD GUIDE\n\nUse the file quantities in 00 START HERE.txt. All dimensions in mm.\nThe 3MF projects and images mentioned here are available in the full kit.\nOlder revision numbers identify parts carried forward unchanged.\n'
for n,(title,body) in enumerate([('Hardware and parts',hw),('Shell and rim printing',shell),('Drivetrain and gear calibration',drive),('Spring installation',spring),('Dual-material wheels',wheels),('Battery box and wiring',wire),('Final assembly and checks',assembly)],1):
 guide+=section(str(n)+'  '+title,body.replace('## ',''))
common['07 Guides/Build guide.txt']=guide.encode()
full=dict(common)
full['08 H2D/1x Shell only.3mf']=c['H2D-V115-Access.3mf']
full['08 H2D/1x Gears and spring seats.3mf']=c['H2D-PETG-V106.3mf']
for k,n in sets.items():full['08 H2D/Wheels - choose one layout/'+n+'.3mf']=c['Wheel-options/'+k+'.3mf']
for src,dst in zip(['V115-underside','V115-rims','V113-installed','V113-detail','V113-box','V113-interior'],['Shell comparison','Rim comparison - new on right','Battery installed','Wire clearance','Battery enclosure','Battery interior']):
 full['09 Pictures/'+dst+'.png']=c['Views/'+src+'.png']
for k,v in c.items():
 if k.startswith('CAD/'):
  stem=Path(k).stem
  name={'V115':'Full car assembly','V106-axle':'Rear bevel gear generator'}.get(stem,paths.get(stem,stem).split('/')[-1])
  full['10 Engineering/CAD/'+re.sub('^[0-9]x ','',name)+Path(k).suffix]=v
 if k.startswith(('tools113/','tools115/','Checks/')):full['10 Engineering/Archive/'+k]=v
full['10 Engineering/Source.txt']=b'Build source https://github.com/sbechtold/batmobile/tree/e9f538bd921427b7f691fbb9ef28929a29df3c26\nThe archived tools use the original repository paths. Rebuild in a complete project workspace.\n'
for title,d in [('STL-Kit',common),('Full-Kit',full)]:
 d['00 START HERE.txt']=(intro+check+(extra if title=='Full-Kit' else '\nThis kit is for STL slicing. The full kit also contains projects and CAD.\n')).encode()
 d['07 Guides/File checksums.sha256']=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 root='Batmobile-V115-'+title
 with zipfile.ZipFile(root+'.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(root+'/'+p,b)
 with zipfile.ZipFile(root+'.zip') as z:
  assert z.testzip()==None and len(z.namelist())==len(d)
  for p,b in d.items():assert sha(z.read(root+'/'+p))==sha(b)
  for ext,src in [('.stl',s)]+([] if title=='STL-Kit' else [(e,c) for e in ['.3mf','.blend','.step','.scad','.py']]):
   def ids(g):return collections.Counter(sha(b) for k,b in g.items() if k.endswith(ext))
   assert ids(d)==ids(src),ext
  assert not any(x.endswith('.zip') for x in d)
  print(root,len(d),'verified',flush=True)
