"""Inspect the rear wheel arch."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
sc.display.shading.color_type='OBJECT'
sc.display.shading.single_color=(.34,.41,.51)
for o in sc.objects:
 o.color=(.045,.055,.07,1) if o.name.startswith(('tire','front-tire')) else (.15,.17,.20,1) if o.name.startswith('rim') else (.34,.41,.51,1)
sc.display.shading.light="STUDIO"
sc.display.shading.studio_light="paint.sl"
sc.display.shading.show_cavity=False
sc.display.shading.show_shadows=False
def view(name,target,offset,span,res):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO' if span else 'PERSP'
 cam.data.lens=focal
 if span:cam.data.ortho_scale=span
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(Path(bpy.data.filepath).stem[:13]+'-'+name+'.png'))
 bpy.ops.render.render(write_still=True)
sc.display.shading.show_cavity=False
sc.display.shading.cavity_type='WORLD'
sc.display.shading.curvature_ridge_factor=1
sc.display.shading.show_shadows=False
sc.render.resolution_percentage=100
if "--fast" in sys.argv:
 sc.render.resolution_percentage=45
 sc.display.render_aa="FXAA"
sc.display.shading.show_cavity=True
sc.display.shading.cavity_type='BOTH'
sc.display.shading.curvature_ridge_factor=.65
sc.display.shading.curvature_valley_factor=1.1
sc.display.shading.cavity_ridge_factor=.35
sc.display.shading.cavity_valley_factor=1.4
sc.display.matcap_ssao_distance=5
sc.display.shading.show_object_outline=False
sc.display.shading.show_specular_highlight=True
for o in sc.objects:
 if o.name=='Cylinder':o.color=(.66,.042,.022,1)
 elif o.name.startswith('Circle.013') or o.name=='Cylinder.001':o.color=(.22,.24,.27,1)
focal=68
if '--inspect-roots' in sys.argv:
 # Render-only diagnostic. Replace custom shading with geometric vertex
 # normals on the inner fin roots. Do not save over the source study.
 import numpy as np
 m=sc.objects['Circle_Circle.002'].data
 def vectors(data,key):
  a=np.empty((len(data),3),'f')
  data.foreach_get(key,a.ravel())
  return a
 p=vectors(m.vertices,'co')
 ids=np.empty(len(m.loops),'i')
 m.loops.foreach_get('vertex_index',ids)
 n=vectors(m.corner_normals,'vector')
 g=vectors(m.vertex_normals,'vector')[ids]
 x,y,z=p[ids].T
 def band(v,a,b):
  t=np.clip(np.minimum(v-a,b-v)/2,0,1)
  return t*t*(3-2*t)
 w=band(x,44,96)*band(abs(y),19,36)*band(z,17,43)
 print('Inverted corner normals in patch',np.sum(((g*n).sum(1)<0)&(w>.99)))
 n+=w[:,None]*(g-n)
 n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1.e-8)
 m.normals_split_custom_set(n.tolist())
 bpy.context.view_layer.update()
 assert np.array_equal(p,vectors(m.vertices,'co'))
 view('root-check',(9,0,23),(302,-306,140),0,(2100,1150))
 sys.exit(0)
view('front',(-7,0,22),(-298,-310,147),0,(2100,1150))
view('rear',(9,0,23),(302,-306,140),0,(2100,1150))
view('side',(0,0,27),(0,-300,0),245,(2100,660))
view('plan',(0,0,25),(0,0,300),245,(2100,940))
view('nose',(0,0,27),(-300,0,0),114,(1250,700))
view('tail',(0,0,27),(300,0,0),114,(1250,700))
