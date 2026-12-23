from pathlib import Path
import numpy as np
def records(p):
 return np.frombuffer(Path(p).read_bytes(),dtype='u1',offset=84).reshape(-1,50)
def pts(a):
 return a[:,12:48].copy().view('<f4').reshape(-1,3,3)
def key(a):
 p=pts(a)
 p[p==0]=0
 first=np.lexsort((p[:,:,2],p[:,:,1],p[:,:,0]),axis=1)[:,0]
 v=p[np.arange(len(a))[:,None],(first[:,None]+np.arange(3))%3]
 return v.reshape(-1,9).view('V36').ravel()
def compare():
 a,b=map(records,['out/V129-shell.stl','out/V130-shell.stl'])
 _,i,j=np.intersect1d(key(a),key(b),assume_unique=True,return_indices=True)
 lose=np.setdiff1d(np.arange(len(a)),i,assume_unique=True)
 add=np.setdiff1d(np.arange(len(b)),j,assume_unique=True)
 for c,ix in [(a,lose),(b,add)]:
  v=pts(c[ix])
  print(len(ix),v.min((0,1)),v.max((0,1)))
  print('outside',np.sum((v[:,:,2]>10).any(1)),np.sum((v[:,:,0]<90).any(1)))
 return a,b,lose,add
if __name__=='__main__':compare()
