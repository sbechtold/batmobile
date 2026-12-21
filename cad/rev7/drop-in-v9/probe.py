from pathlib import Path
import sys,math
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent))
import build as b
d=b.d
g,_=d.gears();print('compound',g.val().BoundingBox().__dict__)
pin,ax,delta=d.bevel(d.NBP,d.NBG,d.BMOD,1.65);x=d.XF+d.BMOD*d.NBG/2
print('pinion axial span',x-ax,x,'spur span',d.SPUR_X-2.8,d.SPUR_X+2.8,'shaft',x-ax-.15,-49.0,'IY',d.IY)
