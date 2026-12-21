"""Use the very same profile generator for both lengths."""
from pathlib import Path
import cadquery as cq,shutil
P=Path('cad/matched23/generate.py')
OUT=Path('build/m28/axles');OUT.mkdir(exist_ok=True)
exec(P.read_text().split('def save(')[0])
for fit,w in zip('ABCD',[W-.10,W,W+.10,W+.20]):
 for name,L in [('front',82),('rear',92)]:
  n=f'{fit}-{name}-{L}mm'
  v=shaft(L,w).val()
  assert v.isValid()
  cq.exporters.export(v,str(OUT/(n+'.stl')),tolerance=.004,angularTolerance=.05)
  cq.exporters.export(v,str(OUT/(n+'.step')))
  if L==92:assert (OUT/(n+'.stl')).read_bytes()==(Path('print/matched23/2-recessed-ends')/(n+'.stl')).read_bytes()
