"""Run with Python 3 and NumPy. Makes a geometry-only 3MF and verifies its meshes."""
from pathlib import Path
import zipfile, numpy as np, xml.etree.ElementTree as ET,hashlib
from collections import Counter
here=Path(__file__).resolve().parent
name=here/'MR106ZZ-Fit-Test.3mf'
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
root=ET.Element('model',unit='millimeter',xmlns=ns)
res=ET.SubElement(root,'resources')
build=ET.SubElement(root,'build')
def export(i,label,v,f,xy):
 o=ET.SubElement(res,'object',id=str(i),type='model',name=label)
 m=ET.SubElement(o,'mesh');vs=ET.SubElement(m,'vertices');ts=ET.SubElement(m,'triangles')
 for x,y,z in v:ET.SubElement(vs,'vertex',x='%.7f'%x,y='%.7f'%y,z='%.7f'%z)
 for a,b,c in f:ET.SubElement(ts,'triangle',v1=str(a),v2=str(b),v3=str(c))
 ET.SubElement(build,'item',objectid=str(i),transform='1 0 0 0 1 0 0 0 1 %s %s 0'%xy)
# The first 1.6 mm is a gripping flange. Radial bumps identify each size.
n=240
a=np.arange(n)*2*np.pi/n
for i,od in enumerate((5.90,5.95,6.00),1):
 r=od/2
 bumps=sum(np.maximum(0,1-(np.angle(np.exp(1j*(a-np.pi/2-j*np.pi/6)))/.22)**2)**2 for j in np.arange(i)-(i-1)/2)
 handle=6+1.7*bumps
 bore=2.15/np.cos(a%(np.pi/3)-np.pi/6)
 rings=[(handle-.16,0),(handle,.16),(handle,1.6),(r,1.6),(r,10.7),(r-.18,11),(bore,11),(bore,.2),(bore+.16,0)]
 v=np.vstack([np.column_stack([rad*np.cos(a),rad*np.sin(a),a*0+z]) for rad,z in rings])
 f=[]
 for k in range(0,len(v),n):
  for j in range(n):
   l=k+j;u=k+(j+1)%n
   b,c=(l+n)%len(v),(u+n)%len(v)
   f.extend([(l,u,c),(l,c,b)])
 export(i,'%s bump - %.2f mm'%(i,od),v,f,(110+i*20,135))
# Hex on a flat, 4 mm across flats
a=np.arange(6)*np.pi/3
v=np.vstack([np.column_stack([a*0+x,4/np.sqrt(3)*np.cos(a),2+4/np.sqrt(3)*np.sin(a)]) for x in (-16,16)])
f=[]
for j in range(6):
 l=(j+1)%6
 f.extend([(j,l,l+6),(j,l+6,j+6)])
for j in range(1,5):f.extend([(0,j+1,j),(6,j+6,j+7)])
export(4,'4.00 mm hex axle',v,f,(150,118))
# Three separate countersink buttons. Hole goes right through for an unloaded head-fit test.
for i,head in enumerate((3.8,4.2,4.6),1):
 n=160
 a=np.arange(n)*2*np.pi/n
 bumps=sum(np.maximum(0,1-(np.angle(np.exp(1j*(a-np.pi/2-j*np.pi/5)))/.25)**2)**2 for j in np.arange(i)-(i-1)/2)
 handle=5+1.6*bumps
 rings=[(handle,0),(handle,3),(head/2,3),(1.15,3-(head-2.3)/2),(1.15,0)]
 v=np.vstack([np.column_stack([rad*np.cos(a),rad*np.sin(a),a*0+z]) for rad,z in rings])
 f=[]
 for k in range(0,len(v),n):
  for j in range(n):
   l=k+j;u=k+(j+1)%n
   b,c=(l+n)%len(v),(u+n)%len(v)
   f.extend([(l,u,c),(l,c,b)])
 export(4+i,'%s bump - M2 seat %.1f mm'%(i,head),v,f,(110+i*20,152))
with zipfile.ZipFile(name,'w',zipfile.ZIP_DEFLATED) as z:
 for path,data in [
 ('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'),
 ('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'),
 ('3D/3dmodel.model',ET.tostring(root,encoding='UTF-8',xml_declaration=True))]:
  z.writestr(zipfile.ZipInfo(path),data,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(name) as z:
 assert z.testzip()==None
 model=ET.fromstring(z.read('3D/3dmodel.model'))
 assert len(model[0])==len(model[1])==7
 for i,o in enumerate(model[0]):
  v=np.array([[float(p.get(c)) for c in 'xyz'] for p in o[0][0]])
  f=np.array([[int(p.get(c)) for c in ['v1','v2','v3']] for p in o[0][1]])
  edges=Counter((j,k) for face in f for j,k in zip(face,np.roll(face,-1)))
  assert all(val==edges[k,j]==1 for (j,k),val in edges.items())
  assert abs(v[:,2].min())<1e-6
  x,y,t=v[f].transpose(1,0,2)
  assert (np.linalg.norm(np.cross(y-x,t-x),axis=1)>1e-9).all()
  assert np.sum(x*np.cross(y,t))>0
  if i<3:
   n=240
   assert np.isclose(np.ptp(v[4*n:5*n,0]),5.90+i*.05)
   assert np.isclose(np.ptp(v[6*n:7*n,1]),4.30)
  elif i==3: assert np.isclose(np.ptp(v[:,2]),4)
  else:
   assert np.isclose(np.ptp(v[320:480,0]),3.8+.4*(i-4))
   assert np.isclose(np.ptp(v[480:640,0]),2.3)
  print(o.get('name'),len(f),'triangles, closed and oriented')
print(hashlib.sha256(name.read_bytes()).hexdigest(),name.name)
