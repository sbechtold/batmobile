"""Update the V94 placements from production parts. Assembly datums are road Z0."""
from pathlib import Path
import runpy,shutil
D=Path('build/m95')
P=D/'parts'
P.mkdir(exist_ok=True)
for src in Path('build/m94').glob('*.stl'):shutil.copyfile(src,P/src.name)
g=runpy.run_path('cad/fit92/parts.py')
part=g['part']
part.__globals__['P']=P
part('plate',D/'chassis')
part('gear10',D/'compound-10T',(62.805,4.801609756705,15.125),(0,90,180))
for tag,x,z,L in [('front',-72.12,13,76),('rear',66.88,15.125,86)]:
 part('shaft-'+tag,D/f'{tag}-axle-{L}-x1',(x,-L/2,z-2),(0,0,90))
# Actuator envelope only, assuming 1 mm above road.
m=g['m'].Manifold
g['solid']('switch-slider',m.cube((6,10.5,5.5)).translate((-64,-5.25,1)))
