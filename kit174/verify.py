from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import sys
p=Path('Batmobile-V174-Complete.zip')
assert sha256(p.read_bytes()).hexdigest()==Path(str(p)+'.sha256').read_text().split()[0]
with ZipFile(p) as z:
 root=p.stem+'/'
 check='07 Guides/File checksums.sha256'
 expected={k:h for h,k in (s.split('  ',1) for s in z.read(root+check).decode().splitlines())}
 assert len(z.namelist())==55 and set(z.namelist())=={root+k for k in list(expected)+[check]}
 for k,h in expected.items():assert sha256(z.read(root+k)).hexdigest()==h,k
 assert expected['01 Body/1x Body shell.stl']=='8cd00918bb72cecac510cd1e8ef6199b69ff897d55506fccd24ab5c7eb5b1954'
 assert expected['01 Body/1x Chassis.stl']=='59c8e23b6142a6f8a0ce690ba377b2b5000d05c818edaa2fa4fbb3bcc24f0cb5'
 assert expected['08 H2D/Wheels - choose one layout/1x Full set.3mf']=='8c7dc13f733e6c1c0d5ce941a732f9d272bc69fe0b7e39c8b6428fcbfa073742'
 assert expected['08 H2D/1x Gears and spring seats.3mf']=='7ab85a9c5ee048d8cf7a9cf5100b6370a1bf7d7d0fd2c2070d22d31165bc32f6'
 guide=z.read(root+'07 Guides/Build guide.txt').decode()
 for s in ['V174 shell','V160 chassis','V123 hatch','−82.5','±7.25','Ø3.26','22 M2×6','M2×8','M2×3','V118','V122','V113','V106','V102','V105','V95','V96']:assert s in guide,s
 for s in ['V116 shell','V123 chassis','−95','V124 chassis']:assert s not in guide
 assert sum(k.endswith('.3mf') for k in expected)==5
 assert sum(k.endswith('.stl') for k in expected)==23
 assert sum(k.endswith('.step') for k in expected)==11
 assert len([k for k in expected if k.endswith('.stl') and k[:2] in ('01','02','03','04','05') and 'B - Print' not in k])==16
print('Verified kit files, part counts, mount locations and hashes')
