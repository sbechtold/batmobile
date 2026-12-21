"""Build printable solid from the approved surface geometry via component voxel union.
Units mm. Grid 0.25/0.30 mm; body shell thickness nominal 2 mm.
Run after export_approved.py (Blender). Requires numpy scipy VTK.
"""
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
import vtk, json,time
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk
P=Path(__file__).resolve().parent;W=P/'work';F=P/'final'
H=.30
ORIGIN=np.array([-120.15,-49.95,-3.25])
MAX=np.array([119.85,49.95,55.85]);N=np.round((MAX-ORIGIN)/H).astype(int)+1
SHAPE=tuple(N[::-1]);Z=ORIGIN[2]+np.arange(N[2])*H;Y=ORIGIN[1]+np.arange(N[1])*H;X=ORIGIN[0]+np.arange(N[0])*H
SEAM=6.5;WALL=2.;MOUNTS=[(-95.,-23.),(-95.,23.),(91.,-23.),(91.,23.)]
BOSS_R=3.8;PILOT_R=1.6;PILOT_DEPTH=3.25;TIP_CLEAR_R=1.15;TIP_CLEAR_DEPTH=5.35
XF=-72.12;XR=66.88;ZF=10.;ZR=15.125;TF=64;TR=78;WF=12;WR=16
def ball(r):
 n=int(np.ceil(r));a=np.arange(-n,n+1);z,y,x=np.meshgrid(a,a,a,indexing='ij');return x*x+y*y+z*z<=r*r
def materialize(r):
 b=np.array(r['bounds']);lo=np.maximum(np.floor((b[0]-ORIGIN)/H).astype(int)-2,0);hi=np.minimum(np.ceil((b[1]-ORIGIN)/H).astype(int)+2,N-1)
 reader=vtk.vtkSTLReader();reader.SetFileName(str(W/'components'/r['file']));reader.Update()
 st=vtk.vtkPolyDataToImageStencil();st.SetInputConnection(reader.GetOutputPort());st.SetOutputOrigin(*ORIGIN);st.SetOutputSpacing(H,H,H)
 ext=[int(v) for i in range(3) for v in [lo[i],hi[i]]];st.SetOutputWholeExtent(*ext);st.Update()
 cv=vtk.vtkImageStencilToImage();cv.SetInputConnection(st.GetOutputPort());cv.SetInsideValue(1);cv.SetOutsideValue(0);cv.SetOutputScalarTypeToUnsignedChar();cv.Update()
 a=vtk_to_numpy(cv.GetOutput().GetPointData().GetScalars()).reshape(tuple((hi-lo+1)[::-1])).astype(bool)
 s=tuple(slice(lo[i],hi[i]+1) for i in [2,1,0]);return s,a
def export_mask(mask,path, smooth=7):
 # VTK FlyingEdges triangulates a binary voxel solid at its half-grid boundary.
 im=vtk.vtkImageData();im.SetDimensions(*map(int,N));im.SetSpacing(H,H,H);im.SetOrigin(*ORIGIN)
 arr=numpy_to_vtk(mask.astype(np.uint8).ravel(),deep=True,array_type=vtk.VTK_UNSIGNED_CHAR);im.GetPointData().SetScalars(arr)
 mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,.5);mc.ComputeNormalsOff();mc.Update()
 # Gentle passband smoothing takes off stair-steps without materially changing the silhouette.
 sm=vtk.vtkWindowedSincPolyDataFilter();sm.SetInputConnection(mc.GetOutputPort());sm.SetNumberOfIterations(smooth);sm.SetPassBand(.15);sm.FeatureEdgeSmoothingOff();sm.BoundarySmoothingOff();sm.NonManifoldSmoothingOff();sm.NormalizeCoordinatesOn();sm.Update()
 tri=vtk.vtkTriangleFilter();tri.SetInputConnection(sm.GetOutputPort());tri.Update()
 normals=vtk.vtkPolyDataNormals();normals.SetInputConnection(tri.GetOutputPort());normals.ConsistencyOn();normals.AutoOrientNormalsOn();normals.SplittingOff();normals.Update()
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetFileTypeToBinary();wr.SetInputConnection(normals.GetOutputPort());wr.Write()
 print(path.name,'triangles',normals.GetOutput().GetNumberOfCells(),flush=True)
def largest(mask):
 labs,n=ndi.label(mask);counts=np.bincount(labs.ravel());counts[0]=0;k=int(counts.argmax())
 return labs==k, labs, counts
def mask_disk(cx,cy,r):
 return (X[None,:]-cx)**2+(Y[:,None]-cy)**2<=r*r
def cylinder(mask,cx,cy,r,lo,hi,value):
 zz=(Z>=lo)&(Z<=hi);disk=mask_disk(cx,cy,r)
 for i in np.flatnonzero(zz):mask[i][disk]=value
def wheel_cut(mask,margin=1.25):
 for x,z,od,track,w in [(XF,ZF,20,TF,WF),(XR,ZR,30.25,TR,WR)]:
  inside=track/2-w/2-margin
  circle=(Z[:,None]-z)**2+(X[None,:]-x)**2<=(od/2+margin)**2
  for yi in np.flatnonzero(np.abs(Y)>=inside):
   mask[:,yi,:]&=~circle
def build_outer():
 records=json.loads((W/'components.json').read_text())
 core=np.zeros(SHAPE,bool);det=np.zeros(SHAPE,bool);empty=[]
 for i,r in enumerate(records):
  if r['nonmanifold']:print('Warning source mesh',r['name'],r['nonmanifold'])
  sl,m=materialize(r);(core if r['role']=='core' else det)[sl]|=m
  if not m.any():empty.append(r['name'])
  if i%20==0:print('voxel components',i,len(records),flush=True)
 print('empty details',empty,flush=True)
 # Weld overlapping detail geometry. Fill submillimeter gaps only.
 combined=core|det
 outer=ndi.binary_closing(combined,structure=ball(2.0),iterations=1)
 outer|=combined # preserve exposed small ridges and tips
 # Place the actual open-bottom seam at 6.5; bumper details below seam are retained later.
 # Candidate disconnected components are evaluated against the main exterior.
 main,labs,counts=largest(outer);print('outer components',sorted(counts[counts>0],reverse=True)[:30],flush=True)
 # Bridge nearby floating details (pipes, rotor, lenses) with minimal local 0.75mm hidden bridges.
 # Components smaller than ~2mm cubed may be lost at the manufacturing resolution; log them.
 sizes=sorted([(int(sz),i) for i,sz in enumerate(counts) if sz>0],reverse=True)
 boxes=ndi.find_objects(labs)
 attached=[];discard=[]
 for sz,k in sizes[1:]:
  bb=boxes[k-1];pad=10
  sl=tuple(slice(max(0,b.start-pad),min(d,b.stop+pad)) for b,d in zip(bb,SHAPE))
  lm=labs[sl]==k;mm=main[sl]
  if not mm.any():discard.append((sz,'no nearby body'));continue
  dist,idx=ndi.distance_transform_edt(~mm,return_indices=True)
  ds=np.where(lm,dist,np.inf);q=np.unravel_index(np.argmin(ds),ds.shape);length=float(ds[q])*H
  if length>2.4:discard.append((sz,round(length,2)));continue
  target=np.array([idx[j][q] for j in range(3)]);q=np.array(q)
  local=main[sl];local|=lm
  # Bridge across empty gap beneath detail, small radius.
  r=2.7
  for c in np.linspace(q,target,max(2,int(np.linalg.norm(q-target)*2)+1)):
   lo=np.maximum(np.floor(c-r).astype(int),0);hi=np.minimum(np.ceil(c+r).astype(int)+1,local.shape)
   zz,yy,xx=np.ogrid[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]
   local[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]|=(zz-c[0])**2+(yy-c[1])**2+(xx-c[2])**2<=r*r
  main[sl]=local;attached.append((sz,round(length,2)))
 del labs,outer,combined
 print('attached',attached,'discard',discard,flush=True)
 np.savez_compressed(W/'outer.npz',outer=main,core=core,detail=det)
 (W/'outer-report.json').write_text(json.dumps(dict(empty=empty,attached=attached,discard=discard,grid_mm=H),indent=2))
def hollow():
 a=np.load(W/'outer.npz');outer=a['outer'];core=a['core'];det=a['detail']
 # Fill only tiny joins in primary envelope, not decorative apertures. Extend the open seam
 # down past ground for the erosion calculation so the cavity does not acquire a floor.
 core=ndi.binary_closing(core,structure=ball(2.0))|core
 lower=(Z>=6.5)&(Z<=8.0);foot=core[lower].any(axis=0)
 # Smooth the opening and connect the central and fender lower solids at seam.
 foot=ndi.binary_closing(foot,structure=ball2(2))
 ext=core.copy();ext[Z<=6.5]=foot
 print('distance for nominal 2mm inner wall',flush=True)
 d=ndi.distance_transform_edt(ext,sampling=H)
 cav=d>WALL
 del d,ext
 # Keep only eroded voids accessible from bottom, prevent hidden sealed cavities in fins etc.
 labs,n=ndi.label(cav);seamlabels=np.unique(labs[Z<6.5]);seamlabels=seamlabels[seamlabels>0];cav=np.isin(labs,seamlabels);del labs
 print('inner cavity volume',cav.sum()*H**3,flush=True)
 shell=outer&~cav
 # Extend flat seam on the primary body only; retain turbine/bumper details below mating plane as approved.
 seamfill=foot&~cav[np.argmin(np.abs(Z-6.65))]
 # Not below plane; fill first upper slice to create coplanar locating ledge.
 seam_i=np.flatnonzero(Z>=SEAM)[0];shell[seam_i]|=seamfill
 # Cut rotating-wheel envelopes with true axles positions (1.25 mm radial and inboard clearance).
 wheel_cut(shell)
 # Add bosses only inside reference envelope; ends join shell roof. Four screw seats at 6.5 mm.
 # Boss and counterscrew positions chosen from CAD opening, checked below.
 bossinfo=[]
 for cx,cy in MOUNTS:
  disk=mask_disk(cx,cy,BOSS_R)
  center=mask_disk(cx,cy,1.1)
  zhit=np.flatnonzero((core[:,center].sum(axis=1)>0)&(Z>SEAM))
  if len(zhit)==0:raise RuntimeError('Mount outside exterior '+str((cx,cy)))
  ztop=Z[zhit.max()]
  # Crop boss at surface envelope. Connect to existing shell via supported roof contact.
  for i in np.flatnonzero((Z>=SEAM)&(Z<=ztop)):
   shell[i][disk]|=core[i][disk] | cav[i][disk]
  # Ensure base of boss reaches mating plane, with reinforcement collar inside footprint.
  for i in np.flatnonzero((Z>=SEAM)&(Z<=SEAM+2.5)):
   shell[i][disk]=True
  cylinder(shell,cx,cy,PILOT_R,SEAM-H,SEAM+PILOT_DEPTH,False)
  cylinder(shell,cx,cy,TIP_CLEAR_R,SEAM-H,SEAM+TIP_CLEAR_DEPTH,False)
  bossinfo.append({'xy':[cx,cy],'top_z':float(ztop),'pilot_diameter':3.2,'pilot_depth':PILOT_DEPTH,'tip_relief_depth':TIP_CLEAR_DEPTH})
 # Check and remove floating fragments (if wheel cut separated a fine piece or top hollow).
 shellmain,labs,counts=largest(shell);print('shell components',sorted(counts[counts>0],reverse=True)[:25],flush=True);del labs
 shell=shellmain
 # Need no enclosed voids that create hidden islands; keep cavity and deliberate exterior cutouts.
 np.savez_compressed(W/'shell.npz',shell=shell,cavity=cav,outer=outer,foot=foot)
 export_mask(shell,W/'body-assembly.stl',8)
 # Geometry dimensional metrics used by mechanical CAD script.
 bottom_z=float(Z[np.where(np.any(shell,axis=(1,2)))[0].min()]-H/2)
 (W/'shell-report.json').write_text(json.dumps(dict(grid_mm=H,wall_nominal_mm=WALL,cavity_mm3=round(cav.sum()*H**3,1),shell_mm3=round(shell.sum()*H**3,1),bosses=bossinfo,bottom_z=bottom_z,removed_voxel_components=sorted(counts[counts>0],reverse=True)[1:]),indent=2,default=int))
 # Save 2D footprint samples and 3D clearance data for precise chassis routing.
 print('done',flush=True)
def ball2(r):
 n=int(np.ceil(r));a=np.arange(-n,n+1);y,x=np.meshgrid(a,a,indexing='ij');return x*x+y*y<=r*r
if __name__=='__main__':
 import sys
 if 'outer' in sys.argv or not (W/'outer.npz').exists():build_outer()
 if 'outer-only' not in sys.argv:hollow()
