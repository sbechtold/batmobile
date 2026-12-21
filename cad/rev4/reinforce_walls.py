"""Maintain approved exterior while bringing main hollow skin to a 2 mm minimum target."""
from voxel_shell import *
s=np.load(W/'shell-two-windows.npz')['shell'].copy()
a=np.load(W/'shell.npz')
core=np.load(W/'outer.npz')['core']
cav=a['cavity']&core & (Z[:,None,None]>=SEAM)
# The inside cavity is not outside air. Extend its envelope below the open
# bottom to prevent a fictitious 2 mm floor appearing across the opening.
filled=s|cav
filled[Z<SEAM]=a['foot']
dist=ndi.distance_transform_edt(filled,sampling=H)
del filled,core
# Clearance exclusions exactly match the approved mechanical shell.
permit=cav.copy()
def cut(x0,x1,y0,y1,z0,z1):
 permit[np.ix_((Z>=z0)&(Z<=z1),(Y>=y0)&(Y<=y1),(X>=x0)&(X<=x1))]=False
for x,y,z in [(XF,11,ZF),(XR,15,ZR)]:
 for yy in [-y,y]:cut(x-9.6,x+9.6,yy-5.6,yy+5.6,6.2,z+6.2)
for x,z,track,width in [(XF,ZF,TF,WF),(XR,ZR,TR,WR)]:
 cut(x-3.2,x+3.2,-(track/2-width/2),track/2-width/2,6.2,z+3.2)
cut(9.4,50.6,-16.6,16.6,6.2,12.7)
cut(13.4,46.6,-11.6,11.6,8,29.6)
cut(-49,-1,-17.6,17.6,6.2,22.2)
cut(XR-11.6,XR+11.6,-7.6,7.6,6.2,ZR+11.6)
wheel_cut(permit)
for x,y in MOUNTS:
 cylinder(permit,x,y,PILOT_R,SEAM-H,SEAM+PILOT_DEPTH,False)
 cylinder(permit,x,y,TIP_CLEAR_R,SEAM-H,SEAM+TIP_CLEAR_DEPTH,False)
# A 2.3 mm voxel-center offset gives roughly 2 mm physical skin after
# surface extraction, grid quantization and limited smoothing.
target=2.30
add=permit&~s&(dist<=target)
# Only keep additions connected to the current material, not floating inside.
new=s|add
new,_,counts=largest(new)
newadd=new&~s
print('added material',round(newadd.sum()*H**3,2),'mm3; affected voxels',newadd.sum())
# Quantify nearest exterior distance of retained interior cavity boundary;
# center-to-center distance estimates (not exact caliper measurements).
def metrics(mask):
 rem=permit&~mask
 inner=rem&ndi.binary_dilation(mask,structure=ndi.generate_binary_structure(3,1))
 d=dist[inner];d=d[d>0]
 return dict(samples=int(len(d)),minimum=float(d.min()),percentiles_mm=[float(x) for x in np.percentile(d,[1,5,50,95])],below_2_mm=int((d<2).sum()))
report=dict(grid_mm=H,target_voxel_center_offset_mm=target,material_added_mm3=round(float(newadd.sum()*H**3),3),before=metrics(s),after=metrics(new),scope='Accessible cavity skin excluding intentional wheel, motor, battery, axle and insert clearances; voxel center distances, not analytic thickness.')
print(report)
(W/'wall-thickness-report.json').write_text(json.dumps(report,indent=2))
np.savez_compressed(W/'shell-wall2mm.npz',shell=new)
