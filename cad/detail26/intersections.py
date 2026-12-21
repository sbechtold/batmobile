import sys, numpy as np
from mathutils.bvhtree import BVHTree
from pathlib import Path
a=np.memmap(sys.argv[-1],dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
x,y,z=a.mean(1).T
for label,mask in [('hood and nose',x<-18),('roof and trunk',(x>7)&(abs(y)<25)&(z>22)),('web',(x>41)&(x<93)&(abs(y)>18)&(abs(y)<28)&(z>20)),('pipes',(x>-44)&(x<29)&(abs(y)>26)&(z>7)&(z<32)),('deck',(x>66)&(x<100)&(abs(y)<19)&(z>25))]:
 v,idx=np.unique(a[mask].reshape(-1,3),axis=0,return_inverse=True)
 f=idx.reshape(-1,3)
 b=BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
 bad=[i for i,j in b.overlap(b) if i<j and not set(f[i]).intersection(f[j])]
 print(label,len(bad),'nonadjacent overlaps',v[f[bad]].mean(axis=1)[:5],flush=True)
