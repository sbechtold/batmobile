set -eu
mkdir -p build/m63
export TMPDIR=$(realpath build/m63)
blender --disable-autoexec -b build/m62/Batmobile-V62-study.blend -t 6 --python-exit-code 1 --python cad/study63/model.py -- build/m63 >build/m63/log
blender --disable-autoexec -b build/m63/Batmobile-V63-study.blend -t 6 --python-exit-code 1 --python cad/study63/check.py >>build/m63/log
for n in 62 63; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study63/section.py >>build/m63/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study63/review.py -- build/m63
done
