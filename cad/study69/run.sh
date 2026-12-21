set -eu
mkdir -p build/m69
export TMPDIR=$(realpath build/m69)
blender --disable-autoexec -b build/m68/Batmobile-V68-study.blend -t 6 --python-exit-code 1 --python cad/study69/model.py -- build/m69 >build/m69/log
blender --disable-autoexec -b build/m69/Batmobile-V69-study.blend -t 6 --python-exit-code 1 --python cad/study69/check.py >>build/m69/log
for n in 68 69; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study69/section.py >>build/m69/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study69/review.py -- build/m69
done
sh cad/study69/sheet.sh
