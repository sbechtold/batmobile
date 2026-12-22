exec(open('cad/drive99/render.py').read().split("render('v98'")[0]+open('cad/drive99/render.py').read().split("render('v98',target,(100,130,82),16)")[1].replace("render('v99',target,(100,130,82),16)","").split("render('mounted'")[0])
import numpy as np
P=D/'parts'
P.mkdir(exist_ok=True)
bpy.context.view_layer.update()
for o in s.objects:
 if o.type!='MESH' or o.name.startswith(('gear10','gear18','Batmobile')):continue
 v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v)
 f=np.empty(len(o.data.loops),'i');o.data.loops.foreach_get('vertex_index',f)
 w=np.array(o.matrix_world)
 xyz=(v.reshape(-1,3)@w[:3,:3].T+w[:3,3])[f].reshape(-1,3,3)
 arr=np.zeros(len(xyz),dtype='3f4,(3,3)f4,u2');arr['f1']=xyz
 (P/(o.name+'.stl')).write_bytes(bytes(80)+len(arr).to_bytes(4,'little')+arr.tobytes())
