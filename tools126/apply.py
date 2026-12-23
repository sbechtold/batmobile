from pathlib import Path
import numpy as np,hashlib,lzma
src=Path('out/V125-shell.stl').read_bytes()
assert hashlib.sha256(src).hexdigest()=='6d92425f7d7c774de01ba16138ac9c63d90a2b0073dfca1679a77b4f786dd977'
records=np.frombuffer(src[84:],dtype='u1').reshape(-1,50).copy()
data=lzma.decompress(Path('tools126/deck.xz').read_bytes())
n=len(data)//54
records[np.frombuffer(data,'<u4',n)]=np.frombuffer(data,'u1',offset=4*n).reshape(n,50)
out=bytes(80)+src[80:84]+records.tobytes()
assert hashlib.sha256(out).hexdigest()=='0d4a8bbcb53faca7f23a9790a205640afd0f3760b4ac41d864263044fcf01e36'
Path('out/V126-shell.stl').write_bytes(out)
