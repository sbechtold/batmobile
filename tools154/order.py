from records import *
import struct
a=records('out/V153-shell.stl')
path=Path('out/V154-shell.stl')
b=records(path)
_,i,j=np.intersect1d(key(a),key(b),assume_unique=True,return_indices=True)
new=b[np.setdiff1d(np.arange(len(b)),j)]
path.write_bytes(bytes(80)+struct.pack('<I',len(b))+a[np.sort(i)].tobytes()+new.tobytes())
