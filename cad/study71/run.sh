set -eu
mkdir -p build/m71
export TMPDIR=$(realpath build/m71)
blender --disable-autoexec -b build/m70/Batmobile-V70-study.blend -t 6 --python-exit-code 1 --python cad/study71/model.py -- build/m71 >build/m71/log
blender --disable-autoexec -b build/m71/Batmobile-V71-study.blend -t 6 --python-exit-code 1 --python cad/study71/check.py >>build/m71/log
for n in 70 71; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study71/section.py >>build/m71/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study71/review.py -- build/m71
done
sh cad/study71/sheet.sh
