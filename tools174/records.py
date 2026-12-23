from pathlib import Path
import numpy as np
def records(p):
 return np.frombuffer(Path(p).read_bytes(),dtype='u1',offset=84).reshape(-1,50)
def pts(a):
 return a[:,12:48].copy().view('<f4').reshape(-1,3,3)
