"""Render the saved V61 study without saving changes to the scene."""
import bpy, sys, subprocess
from mathutils import Vector
from pathlib import Path
out = Path(sys.argv[-1]).resolve()
sc = bpy.context.scene
cam = sc.camera
sc.render.resolution_x, sc.render.resolution_y = 1440, 900
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'
cam.data.type = 'ORTHO'
sc.display.shading.show_cavity = True
sc.display.shading.cavity_type = 'WORLD'
sc.display.shading.curvature_ridge_factor = 1.1
sc.display.shading.color_type = 'SINGLE'
sc.display.shading.single_color = (.52,.57,.63)
def panel(name, views):
    files = []
    for i,(title, target, direction, span) in enumerate(views):
        path = out / f'{name}{i}.png'
        cam.location = Vector(target)+Vector(direction).normalized()*370
        cam.rotation_euler = (-Vector(direction)).to_track_quat('-Z','Y').to_euler()
        cam.data.ortho_scale = span
        sc.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        subprocess.run(['convert',str(path),'-background','#151e28','-gravity','North','-splice','0x84',
                        '-gravity','NorthWest','-font','DejaVu-Sans-Bold','-pointsize','34','-fill','white',
                        '-annotate','+34+20',title,str(path)],check=True)
        files.append(str(path))
    subprocess.run(['montage',*files,'-tile','2x2','-geometry','+4+4','-background','#151e28',
                    '-quality','97',str(out / f'Batmobile-V61-{name}.jpg')],check=True)
panel('rear-angles',[
    ('01   Low rear quarter',(79,-2,28),(1,-.69,.06),131),
    ('02   Opposite rear quarter',(79,2,28),(1,.85,.25),134),
    ('03   Elevated rear',(82,0,30),(1,0,.75),145),
    ('04   High oblique',(78,-2,29),(.68,-1,1.45),167)])
panel('fin-details',[
    ('05   Outer face',(78,-36,42),(.28,-1,.28),86),
    ('06   Inner face',(83,36,43),(.65,-1,.55),86),
    ('07   Along the crest',(84,-37,41),(1,-.196,.18),61),
    ('08   Fender joint from above',(75,-34,41),(-.18,-.5,1),92)])
panel('full-car',[
    ('09   Side profile',(0,0,26),(0,-1,0),256),
    ('10   Front quarter',(0,0,26),(-.75,-1,.33),260),
    ('11   Rear quarter',(0,0,26),(.85,1,.42),266),
    ('12   Overhead',(0,0,26),(0,0,1),258)])
