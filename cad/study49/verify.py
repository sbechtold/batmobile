import sys,numpy as np
from pathlib import Path
d=np.load(Path(sys.argv[1])/'wing.npz')
v,f=d['v'],d['f']
e=np.concatenate([f[:,[i,(i+1)%3]] for i in range(3)])
key=np.sort(e,axis=1)
counts=np.unique(key[:,0]*len(v)+key[:,1],return_counts=True)[1]
print('Quarter triangles per side',len(f),'unpaired or non-manifold edges',sum(counts!=2))
print('Fin / shoulder bounds mm',v.min(0),v.max(0))
assert np.all(counts==2)
assert np.isfinite(v).all()
