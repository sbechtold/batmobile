from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V141-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='55d686d9d8a47184447ced9b9e2a63e800e6538fae377960f8b1136e477a64ae'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools142').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='257fa8e68e1b9097e7a25c82b9698dca71d4778e2f3504652c2e857081b5c990'
Path('out/V142-shell.stl').write_bytes(out)
