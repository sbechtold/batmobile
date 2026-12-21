set -eu
mkdir -p build/m66
export TMPDIR=$(realpath build/m66)
blender --disable-autoexec -b build/m65/Batmobile-V65-study.blend -t 6 --python-exit-code 1 --python cad/study66/model.py -- build/m66 >build/m66/log
blender --disable-autoexec -b build/m66/Batmobile-V66-study.blend -t 6 --python-exit-code 1 --python cad/study66/check.py >>build/m66/log
for n in 65 66; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study66/section.py >>build/m66/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study66/review.py -- build/m66
done
sh cad/study66/sheet.sh
