from build import *
def loft(rows):
 n=len(rows[0]);k=n*(len(rows)-1)
 i=np.arange(k);j=i+1-(i%n==n-1)*n
 a=np.arange(1,n-1)
 f=np.vstack([np.c_[i,j,i+n],np.c_[j,j+n,i+n],np.c_[a*0,a+1,a],np.c_[a*0+k,a+k,a+k+1]])
 m=t.Trimesh(np.vstack(rows),f,process=False)
 if m.volume<0:m.invert()
 assert m.is_volume
 return solid(m)
def bore():
 rows=[]
 for r,d in [(0,-15),(0,-.43),(.018,-.29),(.073,-.17),(.17,-.073),(.29,-.018),(.43,-.028),(.68,.17),(.8,5)]:
  a=np.linspace(0,np.pi,181)
  b=np.r_[np.linspace(-1,.8,8),np.arange(1,10,.42)]
  x=-72.12+(15.362+r)*np.r_[np.ones(len(b)),np.cos(a),-np.ones(len(b))]
  z=np.r_[b,10.15+(15.46+r)*np.sin(a),b[::-1]]
  y=side(x,np.maximum(z,.05))+d if d!=-15 else np.full(len(x),25.21)
  rows.append(np.c_[x,y,z])
 # Cap the end planes with a fan from the middle of the straight bottom.
 n=len(x)
 for k,w in enumerate(rows):
  rows[k]=np.vstack([np.array([-72.12,w[0,1],-1]),w])
 return loft(rows)
def relief(cx,cz,w,h,r,depth,angle=0,bottom=None):
 layers=[]
 for add,d in [(-.12,-depth),(-.058,-depth+.023),(0,-depth+.107),(0,-.13),(.04,-.045),(.135,.01),(.18,.8)]:
  u=[];v=[]
  for k in range(4):
   a=(k+np.linspace(0,1,9))*np.pi/2
   U=(w/2-r)*(1 if k in (0,3) else -1);V=(h/2-r)*(1 if k<2 else -1)
   u.extend(U+(r+add)*np.cos(a));v.extend(V+(r+add)*np.sin(a))
   if k%2 and V>0:
    u.extend([u[-1]]*12);v.extend(np.linspace(V,-V,14)[1:-1])
   if k==3 and V<0:
    u.extend([u[-1]]*12);v.extend(np.linspace(V,-V,14)[1:-1])
  a=np.deg2rad(angle)
  u=np.array(u);v=np.array(v)
  x=cx+u*np.cos(a)-v*np.sin(a);z=cz+v*np.cos(a)+u*np.sin(a)
  y=side(x,z)+d
  layers.append(np.c_[x,y,z])
 return loft(layers)
def cut():
 tools=[bore()]
 for x,h in [(-100.55,6.45),(-97.07,8.42),(-93.59,10.52)]:
  tools.append(relief(x,6.25+h*.45,1.04,h,.51,1.16,24))
 tools.append(relief(-50.47,15.94,4.78,2.1,.43,.84))
 tools.append(relief(-36.6,18.23,6.19,4.42,.52,.42))
 for x in (-37.98,-35.22):tools.append(relief(x,18.23,1.74,2.74,.33,1.15))
 return M.batch_boolean(tools,md.OpType.Add)
if __name__=='__main__':
 o=solid(t.load('out/panel151.stl'))
 print('building',flush=True)
 o=o-both(cut())
 from pipes import relief as mechanical
 trim,detail=mechanical()
 o=(o-both(trim))+both(detail)
 save(o,'out/raw151.stl')
