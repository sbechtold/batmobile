from pathlib import Path
import numpy as np,hashlib,lzma
src=Path('out/V125-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='6d92425f7d7c774de01ba16138ac9c63d90a2b0073dfca1679a77b4f786dd977'
records=np.frombuffer(src[84:],dtype='u1').reshape(-1,50).copy()
data=lzma.decompress(Path('tools127/deck.xz').read_bytes())
n=len(data)//54
records[np.frombuffer(data,'<u4',n)]=np.frombuffer(data,'u1',offset=4*n).reshape(n,50)
out=bytes(80)+src[80:84]+records.tobytes()
assert hashlib.sha256(out).hexdigest()=='7999407f2dc65bb5ec97e45efc58ba606230f96afcffe5b517cdb78d23ab61e2'
Path('out/V127-shell.stl').write_bytes(out)
