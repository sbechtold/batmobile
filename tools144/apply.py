from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V143-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='428da11d0b90c1fda487c21fbbbeba416153a2ab0b0cb6adfa635556ab7255ec'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools144').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='2054afde7b34c1abc5cb08d7e0ad6213e8c2a4c91501126546e067eded7eface'
Path('out/V144-shell.stl').write_bytes(out)
