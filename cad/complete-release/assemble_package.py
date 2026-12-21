from pathlib import Path
import zipfile, hashlib, json, struct
root=Path.cwd()
out=root/'complete-release'
z=out/'batmobile-complete-printable-parts-v5.zip'
a=root/'rev5/out'; b=root/'rev6/out'; w=root/'custom-wheels/out'; x=root/'custom-axles/v3'; old=root/'rev4/final'
items=[]
def add(path,dest):
 assert path.is_file(),path
 items.append((path,dest))
def stl(path,folder='01-PRINT'):
 add(path,folder+'/'+path.name)
 step=path.with_suffix('.step')
 if step.exists():add(step,'04-EDITABLE-CAD/'+step.name)
# Default build
for p in [a/'batmobile-drive-clearance-body-v4.stl',b/'batmobile-front-drive-chassis-v5.stl',b/'motor-screw-down-strap.stl',b/'motor-side-retainer.stl',b/'battery-screw-down-strap.stl',a/'front-drive-compound-gear-test.stl',a/'front-drive-bearing-keeper.stl',w/'front-axle-bevel-gear-bore-b.stl',w/'batmobile-front-petg-rim.stl',w/'batmobile-front-tpu-tire.stl',w/'batmobile-rear-petg-rim.stl',w/'batmobile-rear-tpu-tire.stl',w/'rear-axle-retaining-collar.stl']:
 stl(p)
for p in [w/'lego-cross-bore-fit-test.stl',a/'front-drive-test-chassis.stl',old/'batmobile-v3-insert-fit-test.stl',old/'batmobile-v3-axle-fit-test.stl',old/'batmobile-v3-screw-fit-test.stl',x/'lego-axle-hub-fit-test-v3.stl']:
 stl(p,'02-FIT-TESTS')
for p in [x/'lego-cross-axle-60mm-v3.stl',x/'lego-cross-axle-100mm-v3.stl',w/'batmobile-rear-petg-rim-keyed-optional.stl',a/'front-axle-bevel-gear-test.stl']:
 stl(p,'03-OPTIONAL-PARTS')
for p in [b/'CHASSIS-V5-INSTRUCTIONS.md',w/'WHEEL-PRINT-INSTRUCTIONS.md',a/'front-drive-layout.png',b/'chassis-v5-assembly-preview.png',w/'batmobile-wheel-assembly-preview.png',a/'gear-phase-test.txt',a/'validation.txt',b/'hardware-validation.txt',w/'clearance-validation.txt']:
 add(p,'05-REFERENCE/'+p.name)
# The V4 text has obsolete chassis/strap/switch directions; retain just the drivetrain notes.
txt=(a/'FRONT-DRIVE-README.md').read_text()
(out/'DRIVETRAIN-TEST-NOTES.md').write_text(txt.split('## Full chassis if prototype passes')[0].replace('Test the v2 axle fit before committing','Test the current cross-bore coupon before committing').replace('front-axle-bevel-gear-test.stl: 18T front axle gear; provisional cross hole 4.75 x 1.80','front-axle-bevel-gear-bore-b.stl: 18T front axle gear, matching nominal 4.95 x 2.05 front rim; use only if coupon B fits. Older 4.75 x 1.80 gear is optional.').replace('Use zip ties at motor saddle slots, slide motor as necessary and check tooth alignment.','On the short TEST chassis only, use temporary straps. On the full V5 chassis use its printed screw-down retainers. Check tooth alignment.'))
add(out/'DRIVETRAIN-TEST-NOTES.md','05-REFERENCE/DRIVETRAIN-TEST-NOTES.md')
for s in ['rev6/revise.py','rev4/mechanical.py','rev5/build_drive.py','custom-wheels/build_wheels.py','custom-wheels/matching_gear.py','custom-axles/v3/build_axles_v3.py']:
 add(root/s,'06-SOURCE/'+s)
readme="""# COMPLETE BATMOBILE PRINT PACKAGE — V5 chassis + two-material wheels

This ZIP supersedes the earlier complete-parts ZIP. All current printable models are included, with one default version of each assembly component and alternative/test models in separate folders. No changes to any model geometry were made in creating this ZIP.

## 1. Print the fit tests first
- Print 02-FIT-TESTS/lego-cross-bore-fit-test.stl in PETG. Choose the tightest labeled hole that slides onto your actual axle with minimal rotational play. Current front rim, axle gear and rear collar use B (4.95 x 2.05 mm). If P/Q/A/C/D fits better, have the keyed pieces resized before printing; do NOT scale entire wheels/gears.
- Print 02-FIT-TESTS/batmobile-v3-insert-fit-test.stl for actual M2 heat-set inserts.
- Print short front-drive-test-chassis.stl with the two gears and keepers to test meshing before committing to full chassis. This test block is based on the earlier geometry and uses temporary straps; the full V5 chassis uses screw-down straps. Turn by hand first.
- Optional axle sample test is only if printing replacement axles. Keep your existing LEGO-style axle when possible.

## 2. Main parts (01-PRINT)
| Part file | Quantity | Material |
|---|---:|---|
| batmobile-drive-clearance-body-v4.stl | 1 | PETG or appropriate shell filament |
| batmobile-front-drive-chassis-v5.stl | 1 | PETG |
| motor-screw-down-strap.stl | 1 | PETG |
| motor-side-retainer.stl | 2 | PETG |
| battery-screw-down-strap.stl | 2 | PETG |
| front-drive-compound-gear-test.stl | 1 | PETG |
| front-drive-bearing-keeper.stl | 2 | PETG |
| front-axle-bevel-gear-bore-b.stl | 1 | PETG |
| batmobile-front-petg-rim.stl | 2 | PETG |
| batmobile-front-tpu-tire.stl | 2 | TPU |
| batmobile-rear-petg-rim.stl | 2 | PETG |
| batmobile-rear-tpu-tire.stl | 2 | TPU |
| rear-axle-retaining-collar.stl | 2 | PETG; only if snug |
Total: 21 printed components including 2 rear collars, excluding axles and tests. Reuse gears and keepers from the fit test if they work.

## 3. Axles / optional (03-OPTIONAL-PARTS)
Use your existing LEGO-style cross axles. Target centered lengths 60 mm front and 100 mm rear. If replacements are required, the latest V3 60 and 100 mm printable axles are included (1 each); previous physical fit failures mean dimensions must be checked, not assumed. A 60 mm axle has approximately 4 mm engagement into each front rim at the nominal track. Optional keyed rear rim replaces the round rear rim only if intentionally changing from the free-spinning rear design. Older 18T gear with 4.75 x 1.80 mm bore is a comparison/alternative only, not a second gear to install.

## 4. Hardware (not printed)
- Existing motor with original 12T pinion, 9V battery and connector, slide switch and wires.
- 14 M2x6 screws and 14 compatible M2 heat-set inserts: 4 joining shell/chassis and 10 for motor, battery and switch. Verify insert diameter/length and actual screw fit. Two keepers use four short M2x4 screws total (direct-thread pilots; verify). 
- Optional thin compressible pads under retainers; retain axles securely without binding.

## 5. Printing and assembly
Read CHASSIS-V5-INSTRUCTIONS and WHEEL-PRINT-INSTRUCTIONS in 05-REFERENCE. The body is the existing V4 drive-clearance shell (local inner relief may reduce the nominal 2mm thickness). Do not print an older shell or chassis. Dimensions: 235 mm body length, 139 mm wheelbase, 20 mm front and 30.25 mm rear tire OD, assumed 12/16 mm widths, 3 mm chassis ground clearance. The motor drives front wheels; rears rotate freely. The switch screws downward from inside and its slider faces the bottom opening. All current mesh files are in print orientation, and STEP parts are included where available. The body is supplied as STL, not STEP. Previews depict nominal hardware proxies and previously verified geometry.

Use the V5 retainer layout, not the older V4 front-drive illustration for switch/retainers. Axle bore fit, tire snap fit, electrical rating, torque and gear meshing have not been physically tested. Prototype gears require manual free-turning and supervised testing; disconnect power before adjustments. Check gear and wire clearance, fastener engagement and insert diameter, and do not force a tight part.
"""
# Count: 1+1+1+2+2+1+2+1+2+2+2+2+2 = 21
(out/'START-HERE.md').write_text(readme)
add(out/'START-HERE.md','START-HERE.md')
names=[d for p,d in items]
assert len(names)==len(set(names)),names
# Validate binary STL structure, then archive and verify CRC and exact content digest.
manifest={}
for p,d in items:
 data=p.read_bytes()
 assert data
 if p.suffix=='.stl':
  n=struct.unpack_from('<I',data,80)[0]
  assert len(data)==84+50*n,(p,len(data),n)
 manifest[d]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
 for p,d in items:f.write(p,d)
 f.writestr('FILE-MANIFEST.json',json.dumps(manifest,indent=2))
with zipfile.ZipFile(z) as f:
 assert f.testzip() is None
 for d,m in manifest.items():assert hashlib.sha256(f.read(d)).hexdigest()==m['sha256']
 print(z, 'files:',len(f.namelist()), 'STLs:',sum(n.endswith('.stl') for n in f.namelist()), 'bytes:',z.stat().st_size)
 print('\n'.join(n for n in f.namelist() if n.endswith('.stl')))
