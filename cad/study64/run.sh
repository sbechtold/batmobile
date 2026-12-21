set -eu
mkdir -p build/m64
export TMPDIR=$(realpath build/m64)
blender --disable-autoexec -b build/m63/Batmobile-V63-study.blend -t 6 --python-exit-code 1 --python cad/study64/model.py -- build/m64 >build/m64/log
blender --disable-autoexec -b build/m64/Batmobile-V64-study.blend -t 6 --python-exit-code 1 --python cad/study64/check.py >>build/m64/log
for n in 63 64; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study64/section.py >>build/m64/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study64/review.py -- build/m64
done
