from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V130-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='7a690ea878a42d884d7d0fc6d8e39429b882ac3040d916dc2e7588a3b8559ce2'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools131').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='20ded16c7881c153c522ce4390bd563400bbe904515811add1eb753254ab05ea'
Path('out/V131-shell.stl').write_bytes(out)
