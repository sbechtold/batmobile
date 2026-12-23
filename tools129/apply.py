from pathlib import Path
import numpy as np,hashlib,lzma
src=Path('out/V128-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='f9ba8e44cd67073494cedc927b170e060425b9d3790b07eac6c5eb9fcbec77fb'
records=np.frombuffer(src[84:],dtype='u1').reshape(-1,50).copy()
data=lzma.decompress(Path('tools129/deck.xz').read_bytes())
n=len(data)//54
records[np.frombuffer(data,'<u4',n)]=np.frombuffer(data,'u1',offset=4*n).reshape(n,50)
out=bytes(80)+src[80:84]+records.tobytes()
assert hashlib.sha256(out).hexdigest()=='0e326e9e2b359a2d250e831be9c3e6d5e38ea431d541cb417e7d822282fee510'
Path('out/V129-shell.stl').write_bytes(out)
