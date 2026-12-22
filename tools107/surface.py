from build import *
from scipy.spatial import cKDTree
a=t.load(O/'V107-shell.stl');b=t.load(io.BytesIO(lzma.decompress((D/'Batmobile-V98-shell.stl.xz').read_bytes())),file_type='stl')
def compare(v):
 q=v[cKDTree(a.vertices).query(v)[0]>0]
 if len(q): print(len(q),'nonmatching samples, maximum distance to surface mm',t.proximity.closest_point(a,q)[1].max())
 else:print('All vertices matched')
v=b.vertices
print('Prior vertices outside interior edit box')
compare(v[(v[:,0]<-51.01)|(v[:,0]>43.01)|(abs(v[:,1])>29.01)|(v[:,2]<3.49)|(v[:,2]>23.01)])
print('Mirror check')
compare(a.vertices*[1,-1,1])
print('Volume removed mm3',b.volume-a.volume)
