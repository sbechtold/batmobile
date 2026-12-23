from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V136-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b00fdb41bff49971fa44cabe518d17571e557064b818be30b69b277e5205c904'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools137').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='eeb23a93b8cea750fd44d1c364f65ef5d2ef88000a50bf6c5315c1bca997ace5'
Path('out/V137-shell.stl').write_bytes(out)
