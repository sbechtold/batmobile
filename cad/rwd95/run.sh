set -eu
mkdir -p build/m30 build/m92/parts build/m94 build/m95
test -f build/m91/Batmobile-V91-exterior-proof.stl
python cad/flat29/wheels.py
python cad/profile30/tire.py
python cad/fit92/parts.py
python cad/layout94/test.py
python cad/rwd95/bevel.py
sh cad/rwd95/shell.sh
python cad/rwd95/roll.py print/wide10/compound-wide-10T.stl
python cad/rwd95/roll.py build/m95/compound-10T.stl
sh cad/rwd95/drive.sh
for job in wheels render; do blender -b -t 5 --python-exit-code 1 -P cad/rwd95/$job.py; done
sh cad/rwd95/sheet.sh
blender -b build/m95/Batmobile-V95-assembly.blend -t 5 --python-exit-code 1 -P cad/rwd95/verify.py
python cad/rwd95/package.py
