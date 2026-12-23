from parts import *
from scipy.interpolate import CubicSpline
def tube(nodes,r=.8):
 p=np.array(nodes,float)
 u=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
 f=CubicSpline(u,p,bc_type='natural')
 a=np.linspace(0,u[-1],int(u[-1]*5)+2)
 tangent=f(a,1);tangent/=np.linalg.norm(tangent,axis=1)[:,None]
 count=32; ang=np.arange(count)*2*np.pi/count
 q=[];v=np.eye(3)[np.argmin(abs(tangent[0]))]
 for pt,d in zip(f(a),tangent):
  v-=v.dot(d)*d;v/=np.linalg.norm(v)
  q.extend(pt+r*(np.cos(ang)[:,None]*v+np.sin(ang)[:,None]*np.cross(d,v)))
 faces=[]
 for i in range(len(q)-count):
  j=i+1 if (i+1)%count else i+1-count
  faces.extend([[i,j,j+count],[i,j+count,i+count]])
 for i in range(1,count-1):
  n=len(q)-count
  faces.extend([[0,i+1,i],[n,n+i,n+i+1]])
 return M(t.Trimesh(q,faces))
def wires():
 rail=[(1,22.2,12.2),(-4,22.2,12.2),(-16,22.2,12.2),(-30,22.2,12.2),(-42,22.2,12.2),(-47.8,22.2,12.2),(-50,20,14),(-53,17.5,15.8),(-57,16.6,16.3),(-60.7,13,18.5),(-62.8,7,19),(-63.1,3,18.9)]
 return {'Red':tube([(-2.8,1,16.6),(-1.1,1,16.6),(.35,1.15,16.7),(1.45,4,18),(1.6,8,22),(.95,12,25.6),(.45,16.4,24.2),(-1.2,17.9,21), (1.7,17.5,17.9),(4.45,19.8,14.8)]+rail),
 'Yellow':tube([(4.85,-10.5,24),(2.6,-11,23),(1.4,-15.5,19),(4.35,-19.8,14.8)]+[(x,-y,z) for x,y,z in rail]),
 'Black':tube([(-2.8,-1,16.6),(-1.1,-1,16.6),(.35,-1.15,16.7),(1.7,-4,16.5),(1.8,-9.6,15),(.9,-14,15),(-.5,-17.8,18),(-.6,-17.5,22),(.85,-12,26.8),(1.4,-3,28),(1.1,3.5,26.7),(4.85,4.5,24)])}
def hardware():
 return {'LugA':box(-63.8,-62.4,2.45,3.55,17.4,19.45),'LugB':box(-63.8,-62.4,-3.55,-2.45,17.4,19.45),'Snap':box(-8.75,-2.75,-10,10,10,24),'TabA':box(4.7,6.26,3.65,5.35,23.3,24.7),'TabB':box(4.7,6.26,-11.35,-9.65,23.3,24.7)}
if __name__=='__main__':
 for n,m in (wires()|hardware()).items():save(m,'model113-'+n)
