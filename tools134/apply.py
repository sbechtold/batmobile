from pathlib import Path
import numpy as np,hashlib,lzma,struct
src=Path('out/V133-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='d6fc227301132863c65887514187542d7c58cee45ebba7477439b65cac63e305'
a=np.frombuffer(src,dtype='u1',offset=84).reshape(-1,50)
data=lzma.decompress(b''.join(p.read_bytes() for p in sorted(Path('tools134').glob('quarter*.xzpart'))))
n=struct.unpack_from('<I',data)[0]
ids=np.frombuffer(data,'<u4',n,4)
faces=np.delete(a,ids,axis=0).tobytes()+data[4+4*n:]
out=bytes(80)+struct.pack('<I',len(faces)//50)+faces
assert hashlib.sha256(out).hexdigest()=='d7da07e6c098184ca70974796cc9677f31921a881e49e1c11d3ca87e442eeefb'
Path('out/V134-shell.stl').write_bytes(out)
