"""Build and verify a standalone kit or supply its exact files to the full packager."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
def parts():
    files={}
    for name in ['chassis','bearing-cap-x4','front-axle-76-x1','rear-axle-86-x1','test-seat-x1','rim-x4','front-bicone-x1']:
        src=Path('print/hex-b' if name in ('rim-x4','front-bicone-x1') else 'print/split')
        for ext in ['stl','step']:
            folder='CAD' if ext=='step' else ('01-new' if name=='chassis' else '03-split-drive')
            files[f'{folder}/{name}.{ext}']=src/f'{name}.{ext}'
    for name in ['PRINT.md','front-assembly.jpg']:
        files['03-split-drive/'+name]=Path('print/split')/name
    for folder,ext in [('05-drive','stl'),('CAD','step')]:
        name='compound-gear-10T.'+ext
        files[folder+'/'+name]=Path('print/pinion')/name
    return files

def pack(out,files):
    with ZipFile(out,'w',ZIP_DEFLATED,compresslevel=6) as z:
        for key,p in sorted(files.items()):
            z.writestr(key,p.read_bytes())
    with ZipFile(out) as z:
        assert z.testzip() is None and sorted(z.namelist())==sorted(files)
        for key,p in files.items():
            assert z.read(key)==p.read_bytes()
    print('Verified',len(files),'files in',out)

if __name__=='__main__':
    pack('print/Batmobile-Split-Axles.zip',parts())
