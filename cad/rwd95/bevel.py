from pathlib import Path
import runpy
g=runpy.run_path('cad/wide10/build.py')
cq=g['cq']
X,Y=g['X'],g['Y']
g['save'].__globals__['D']=Path('build/m95')
rows=[(3.95,1.66,2.40,7.8,6.75),(4.65,1.81,2.99,7.7,5.8),(5.40,2.12,4.05,8.6,4.5)]
old=cq.importers.importStep('cad/rev5/out/front-drive-compound-gear-test.step')
body=old.cut(cq.Workplane('XY').box(12,18,18).translate((X+5.4-6,Y,10)))
pin=g['teeth'](rows,10,0).rotate((0,0,0),(0,1,0),90).translate((X,Y,10))
part=body.union(pin).clean()
upright=part.translate((-X-3.95,-Y,-10)).rotate((0,0,0),(0,1,0),-90)
g['save'](upright,'compound-10T',upright)
