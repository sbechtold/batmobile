from build import *
def read(n):return M(t.load(O/('V107-'+n+'.stl'))).translate((0,0,5))
c,h,s=map(read,['chassis','hatch','shell'])
sweep=box(-54,-3,-13,13,-22,25.5)+box(-3,3,-10,10,-22,24)
parts=[(p.stem,M(t.load(p,file_type='stl'))) for p in sorted(O.glob('*.mesh'))]
print('Battery sweep X -54 to -3, Y +/-13; snap X -3 to 3 Y +/-10 Z max 24. Road Z0. Units mm.')
print('Other objects',len(parts))
def check(a,b,label):
 if np.any(np.array(a.bounding_box()[3:])<=b.bounding_box()[:3]) or np.any(np.array(b.bounding_box()[3:])<=a.bounding_box()[:3]):return
 v=(a^b).volume()
 if abs(v)>1e-5:print('Overlap mm3',label,v,flush=True)
for n,b in parts:
 if n!='battery':check(sweep,b,'sweep '+n)
 check(c,b,'chassis '+n);check(h,b,'hatch '+n)
check(sweep,c,'battery travel chassis');check(c,h,'chassis vs hatch')
for n,b in [('chassis',c),('hatch',h),('sweep',sweep)]+parts:
 if n.startswith('M2-body'):continue
 check(s,b,'shell '+n)
print('End of intersection report. Original body screws excluded from shell test. Inserts, wiring, solder and real connector unmodeled.')
