from pathlib import Path
import runpy
kit=runpy.run_path('cad/split/package.py')
D=Path('build/m36')
B=Path('print/base')
files=kit['parts']()
files.update({'PRINT.md':Path(__file__).with_name('PRINT.md'),
              '01-new/Batmobile-V36-shell.stl':D/'Batmobile-V36-shell.stl',
              '04-wheels/front-tire-x2.stl':D/'front-tire.stl',
              '04-wheels/rear-tire-x2.stl':D/'tire.stl',
              'CAD/front-tire.step':D/'front-tire.step','CAD/tire.step':D/'tire.step'})
for name in ['preview.jpg','angles.jpg','outlines.png']:
    files[name]=D/('Batmobile-V36-'+name)
for p in sorted(B.glob('*.stl')):
    if not p.name.startswith('front-drive-') and 'tire' not in p.name and 'chassis' not in p.name:
        files[('05-drive/' if 'front-drive' in p.name else '06-straps/')+p.name]=p
for name in ['All-4-Wheels.3mf','Front-26mm.3mf','Rear-30.25mm.3mf','Aligned-STLs.zip','PRINT.md','plate.jpg']:
    files['04-wheels/H2D/'+name]=Path('print/h2d')/name
assert len(files)==44,len(files)
kit['pack'](D/'Batmobile-V36-complete.zip',files)
