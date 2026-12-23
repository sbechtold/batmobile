from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V138-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='123564f1f2b1df83e84d251065be39090d01af38a238844a7fac71c08c98ee0f'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools139').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='8b2d4a568174cd7e9083886133156e922d931a3f45ed9b1b262347b9ba3209be'
Path('out/V139-shell.stl').write_bytes(out)
