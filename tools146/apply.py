from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V145-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='3daff93fb7d1d57343975a23224c472f822a905fbdc334e817a7fcff99151747'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools146').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=="826a3718999612cb0c2fda3b75f53e65e625d942f125b23f8083ae0a335766cc"
Path('out/V146-shell.stl').write_bytes(out)
