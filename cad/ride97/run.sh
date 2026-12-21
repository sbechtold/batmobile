set -eu
echo '0eebce67992a475b4a5281064392e6f97419670d2b0e787db49bfa1fc745f0d0  Batmobile-V95-complete.zip' | sha256sum -c -
mkdir old
unzip -q Batmobile-V95-complete.zip -d old
mkdir -p build/m97
python cad/switch96/build.py
for i in chassis rotation seat; do python cad/ride97/$i.py >build/m97/$i.log; done
python cad/ride97/roll.py old/Mechanics/compound-10T.stl >build/m97/roll.log
blender -b -t 4 --python-exit-code 1 -P cad/ride97/wheels.py >build/m97/wheels.log
sh cad/ride97/inspect.sh >build/m97/assembly.log
blender -b build/m97/Batmobile-V97-assembly.blend -t 4 --python-exit-code 1 -P cad/ride97/verify.py >build/m97/verify.log
sh cad/ride97/views.sh
cat build/m97/*.log >build/m97/Checks.txt
python cad/ride97/package.py
