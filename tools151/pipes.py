from fill import *
# Dimensions below are in the inclined plane of the mechanical recess.
def prism(points,y,h):
 return md.CrossSection([np.array(points,dtype=float)]).extrude(h).rotate((90,0,0)).translate((0,y+h,0))
def box(x,z,w,h,r,y,d):
 rect=md.CrossSection.square((w-2*r,h-2*r),True).offset(r,md.JoinType.Round,quality=32)
 return rect.extrude(d).rotate((90,0,0)).translate((x,y+d,z))
def disc(x,z,r,y,d):
 return M.cylinder(d,r,r,48).rotate((-90,0,0)).translate((x,y,z))
def tube(a,b,r,y):
 x,z=a;dx,dz=np.subtract(b,a)
 return M.cylinder(np.hypot(dx,dz),r,r,32).rotate((0,np.degrees(np.arctan2(dx,dz)),0)).translate((x,y,z))
def relief():
 parts=[]
 def run(pts,r):
  for a,b in zip(pts,pts[1:]):
   parts.append(tube(a,b,r,.33))
  for x,z in pts[1:-1]:parts.append(M.sphere(r,32).translate((x,.33,z)))
 run([(-32.02,3.17),(-29.9,3.17),(-26.07,6.13),(-10.31,6.13),(-7.31,8.77),(-6.14,10.21)],1.07)
 run([(-23.55,2.41),(-11.71,2.41),(-7.42,4.7),(-2.41,4.7)],.99)
 for x,z,r in [(-30.2,3.17,1.36),(-24.45,6.13,1.39),(-22.95,2.41,1.23),(-13.17,6.13,1.37),(-13.17,2.41,1.25),(-5.3,4.7,1.29)]:
  parts.append(tube((x-.59,z),(x+.59,z),r,.36))
 # The original pump has a stepped cap, the central block six horizontal ribs.
 parts.extend([box(-16.95,5.13,3.8,9.57,.42,-.4,2.12),box(-16.95,5.13,3.42,9.25,.33,1.57,.61)])
 for i in range(6):
  parts.append(box(-16.95,1.48+1.46*i,3.56,.81,.29,2.11,.63))
  parts.append(tube((-18.39,1.48+1.46*i),(-15.51,1.48+1.46*i),.36,2.65))
 parts.extend([disc(-6.86,11.21,2.79,-.47,1.38),disc(-6.86,11.21,2.41,.83,.73),disc(-6.86,11.21,1.32,1.51,.84),disc(-6.86,11.21,.85,2.3,1.38)])
 floor=prism([(-31.38,.38),(-2.72,.38),(-2.72,15.48),(-31.38,9.11)],-1.15,1.15)
 parts.append(floor)
 cut=prism([(-31.42,.29),(-2.74,.29),(-2.74,15.60),(-31.42,9.17)],-.04,12.1)
 def map_side(o):return o.transform(((1,0,0,0),(-.105,1,0,32.28),(0,0,1,0)))
 return map_side(cut),map_side(M.batch_boolean(parts,md.OpType.Add))
