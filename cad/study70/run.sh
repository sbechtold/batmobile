set -eu
mkdir -p build/m70
export TMPDIR=$(realpath build/m70)
blender --disable-autoexec -b build/m69/Batmobile-V69-study.blend -t 6 --python-exit-code 1 --python cad/study70/model.py -- build/m70 >build/m70/log
blender --disable-autoexec -b build/m70/Batmobile-V70-study.blend -t 6 --python-exit-code 1 --python cad/study70/check.py >>build/m70/log
for n in 69 70; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study70/section.py >>build/m70/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study70/review.py -- build/m70
done
sh cad/study70/sheet.sh
