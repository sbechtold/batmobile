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
    if p.name!='front-drive-compound-gear-test.stl' and 'tire' not in p.name and 'chassis' not in p.name:
        files[('05-drive/' if 'front-drive' in p.name else '06-straps/')+p.name]=p
assert len(files)==31,len(files)
kit['pack'](D/'Batmobile-V36-complete.zip',files)
