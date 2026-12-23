from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V139-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8b2d4a568174cd7e9083886133156e922d931a3f45ed9b1b262347b9ba3209be'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools140').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='9d6c229f6534a38952c4182181f68032be9d9b51ae657bf79c13df7f170dc405'
Path('out/V140-shell.stl').write_bytes(out)
