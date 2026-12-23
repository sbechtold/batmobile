from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V135-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='c33f7fb5ad6ce82005cffcf6d21d53960f9d09aa4af13ffc167311d435b622fa'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools136').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='b00fdb41bff49971fa44cabe518d17571e557064b818be30b69b277e5205c904'
Path('out/V136-shell.stl').write_bytes(out)
