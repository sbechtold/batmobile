from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V137-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='eeb23a93b8cea750fd44d1c364f65ef5d2ef88000a50bf6c5315c1bca997ace5'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools138').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='123564f1f2b1df83e84d251065be39090d01af38a238844a7fac71c08c98ee0f'
Path('out/V138-shell.stl').write_bytes(out)
