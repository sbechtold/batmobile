"""Build and verify a standalone kit or supply its exact files to the full packager."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
def snap():
    root=Path('print/snap')
    files={'03-split-drive/'+n:root/n for n in ['SNAP.md','snap-assembly.jpg']}
    for name in ['chassis','compound-cover-x1','test-mount-x1']:
        folder='01-new' if name=='chassis' else '03-split-drive'
        files[folder+'/'+name+'.stl']=root/(name+'.stl')
        files['CAD/'+name+'.step']=root/(name+'.step')
    return files

def parts():
    files=snap()
    for name in ['bearing-cap-x4','front-axle-76-x1','rear-axle-86-x1','test-seat-x1','rim-x4']:
        src=Path('print/hex-b' if name=='rim-x4' else 'print/split')
        for ext in ['stl','step']:
            folder='CAD' if ext=='step' else ('01-new' if name=='chassis' else '03-split-drive')
            files[f'{folder}/{name}.{ext}']=src/f'{name}.{ext}'
    for name in ['PRINT.md','front-assembly.jpg']:
        files['03-split-drive/'+name]=Path('print/split')/name
    files.update(gears())
    return files

def gears():
    base=Path('print/wide10')
    names=['compound-wide-10T','bi-cone-wide-18T']
    files={folder+'/'+name+'.'+ext:base/(name+'.'+ext)
           for name in names for folder,ext in [('05-drive','stl'),('CAD','step')]}
    for name in ['GEARS.md','comparison.jpg']:
        files['05-drive/'+name]=base/name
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
    pack('print/Batmobile-Snap-Mount.zip',snap())
    pack('print/Batmobile-Matched-Gears.zip',gears())
    pack('print/Batmobile-Split-Axles.zip',parts())
