"""Check saved CAD and print files, plus the local links in the project guides."""
from pathlib import Path
import hashlib,sys,re
root=Path(__file__).resolve().parents[1]
manifest=root/'evidence/inputs.sha256'
paths=[p for folder in ['cad','print'] for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
lines=''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n' for p in sorted(paths))
if sys.argv[1:]==['--write']:manifest.write_text(lines)
if manifest.read_text()!=lines:sys.exit('Input list or hash mismatch. Review changed, extra or missing files.')
for p in [*root.glob('*.md'),*(root/'specs').glob('*.md')]:
 for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not url.startswith(('https://','http://','#')) and not (p.parent/url.split('#')[0]).exists():sys.exit(f'Broken link in {p.name} to {url}')
print(len(paths),'verified CAD and print files. Guide links resolve.')
