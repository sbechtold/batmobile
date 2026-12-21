from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root = Path('print/hex-b')
dest = root.parent/'Batmobile-Hex-B.zip'
files = sorted(root.iterdir())
assert len(files)==15
with ZipFile(dest,'w',compression=ZIP_DEFLATED) as z:
    for path in files:
        folder = {'.stl':'STL/', '.step':'STEP/', '.md':''}[path.suffix]
        z.writestr(folder+path.name,path.read_bytes())
with ZipFile(dest) as z:
    assert z.testzip() is None
    for key in z.namelist():
        assert z.read(key)==(root/Path(key).name).read_bytes()
