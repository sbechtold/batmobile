"""Run from checkout. Always work on a disposable copy of the CAD inputs."""
from pathlib import Path
import argparse,subprocess,sys,shutil,tempfile,hashlib
from checkpoint import decode
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('task',choices=['shell','matched','chassis','all'])
parser.add_argument('--check',action='store_true',help='compare STLs to the saved baseline')
args=parser.parse_args()
out=root/'build'
out.mkdir(exist_ok=True)
def run(script):
 subprocess.run([sys.executable,str(script)],cwd=script.parent,check=True)
def export(src,dest,ref=None):
 dest.parent.mkdir(exist_ok=True,parents=True)
 shutil.copy2(src,dest)
 digest=hashlib.sha256(dest.read_bytes()).hexdigest()
 print(digest,dest.relative_to(root),flush=True)
 if args.check:
  expected=hashlib.sha256(ref.read_bytes()).hexdigest() if ref else '810c6430425e161a19686ea46e47c70f94899f96143580221d63b9d20880cbda'
  if digest!=expected:raise ValueError(f'{dest} differs from baseline. Inspect geometry, dependency versions and STL metadata.')
with tempfile.TemporaryDirectory(dir=out) as work:
 cad=Path(work)/'cad'
 shutil.copytree(root/'cad',cad,ignore=shutil.ignore_patterns('__pycache__'))
 r=cad/'rev7'
 if args.task in ['matched','all']:
  m=cad/'matched23'
  run(m/'generate.py')
  # Remove stale generated collar files from earlier builds.
  for path in [out/'matched23/1-common/optional-collar.stl',out/'STEP/1-common/optional-collar.step']:
   path.unlink(missing_ok=True)
  for src in (m/'STL').rglob('*.stl'):
   key=src.relative_to(m/'STL')
   export(src,out/'matched23'/key,root/'print/matched23'/key)
  shutil.copytree(m/'STEP',out/'STEP',dirs_exist_ok=True)
 if args.task in ['chassis','all']:
  f=r/'front-bore-v14'
  run(f/'fix_front_bores.py')
  name='batmobile-front-drive-chassis-v14-front-bore-5p5'
  export(f/(name+'.stl'),out/(name+'.stl'),root/'print/base'/(name+'.stl'))
  shutil.copy2(f/(name+'.step'),out)
 if args.task in ['shell','all']:
  prev=r/'cosmetic-v21'
  mesh=prev/'mesh.xz'
  with mesh.open('wb') as target:
   for part in sorted(prev.glob('mesh.xz.[0-9][0-9]')):
    with part.open('rb') as f:shutil.copyfileobj(f,target)
  decode(mesh,prev/'batmobile-body-v21-cosmetic-refinement-assembly.stl')
  run(r/'hood-v22/reshape.py')
  name='batmobile-body-v22-refined-hood.stl'
  export(r/'hood-v22'/name,out/name)
  shutil.copy2(next((r/'hood-v22').glob('*-assembly.stl')),out)
  # Keep the approved V22 parent and generate the current V24 print separately.
  dst=Path(work)/'v24'
  dst.mkdir()
  shutil.copy2(next((r/'hood-v22').glob('*-assembly.stl')),dst)
  subprocess.run(['blender','-b','-t','6','--python-exit-code','1','--python',str(cad/'detail24/bridge.py'),'--',str(dst)],check=True)
  subprocess.run([sys.executable,str(cad/'detail24/sculpt.py'),str(dst)],check=True)
  v24=dst/'Batmobile-V24-shell.stl'
  digest=hashlib.sha256(v24.read_bytes()).hexdigest()
  print(digest,v24.name,flush=True)
  if args.check and digest!=(root/'evidence/v24.sha256').read_text().split()[0]:
   raise ValueError('V24 hash differs. Inspect Blender version and geometry before promoting the build.')
  for path in [v24,dst/'v24-assembly.stl']:shutil.copy2(path,out)
  subprocess.run(['blender','-b','-t','6','--python-exit-code','1','--python',str(cad/'detail25/rotor.py'),'--',str(dst)],check=True)
  subprocess.run([sys.executable,str(cad/'detail25/refine.py'),str(dst)],check=True)
  v25=dst/'Batmobile-V25-shell.stl'
  digest=hashlib.sha256(v25.read_bytes()).hexdigest()
  print(digest,v25.name,flush=True)
  if args.check and digest!=(root/'evidence/v25.sha256').read_text().split()[0]:
   raise ValueError('V25 hash differs. Inspect shell before promoting the build.')
  for path in [v25,dst/'v25-assembly.stl']:shutil.copy2(path,out)
  subprocess.run([sys.executable,str(cad/'detail25/refine.py'),str(dst),'--bare-hood'],check=True)
  subprocess.run([sys.executable,str(cad/'detail26/profile.py'),str(dst)],check=True)
  v26=dst/'Batmobile-V26-shell.stl'
  digest=hashlib.sha256(v26.read_bytes()).hexdigest()
  print(digest,v26.name,flush=True)
  if args.check and digest!=(root/'evidence/v26.sha256').read_text().split()[0]:
   raise ValueError('V26 hash differs. Inspect shell before promoting the build.')
  for path in [v26,dst/'v26-assembly.stl']:shutil.copy2(path,out)
