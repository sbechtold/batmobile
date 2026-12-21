set -eu
mkdir -p build/m73
export TMPDIR=$(realpath build/m73)
blender --disable-autoexec -b build/m72/Batmobile-V72-study.blend -t 6 --python-exit-code 1 --python cad/study73/model.py -- build/m73 >build/m73/log
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 --python cad/study73/check.py >>build/m73/log
for n in 72 73; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study73/section.py >>build/m73/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study73/review.py -- build/m73
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study73/reference.py -- build/m73
done
sh cad/study73/sheet.sh
