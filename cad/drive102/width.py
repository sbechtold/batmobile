"""Check both root and crest chords along ruled lofts against V99."""
import ast, math
from pathlib import Path
def rows(rev,key):
 tree=ast.parse(Path(f'cad/drive{rev}/build.py').read_text())
 return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==key)
def chord(row,i):
 return 2*row[i]*math.sin(math.radians(row[i+2]))
def value(table,x,i):
 if x<=table[0][0]:return chord(table[0],i)
 for a,b in zip(table,table[1:]):
  if x<=b[0]:
   return chord(a,i)+(chord(b,i)-chord(a,i))*(x-a[0])/(b[0]-a[0])
 raise ValueError(x)
for k in ['pin','out']:
 old,new=rows(99,k),rows(102,k)
 assert new[0][0]<=old[0][0] and new[-1][0]==old[-1][0]
 for i in [1,2]:
  # Linear between stations, hence comparing the combined knots suffices.
  dx=[value(new,r[0],i)-value(old,r[0],i) for r in old+new]
  print(k,['','root','crest'][i],'minima V99 V102',*[min(chord(r,i) for r in t) for t in [old,new]],'minimum change',min(dx))
  assert min(dx)>=-1e-9
