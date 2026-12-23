from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V129-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='0e326e9e2b359a2d250e831be9c3e6d5e38ea431d541cb417e7d822282fee510'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(Path('tools130/panel.xz').read_bytes())
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='7a690ea878a42d884d7d0fc6d8e39429b882ac3040d916dc2e7588a3b8559ce2'
Path('out/V130-shell.stl').write_bytes(out)
