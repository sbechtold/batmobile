set -eu
mkdir -p build/m67
export TMPDIR=$(realpath build/m67)
blender --disable-autoexec -b build/m66/Batmobile-V66-study.blend -t 6 --python-exit-code 1 --python cad/study67/model.py -- build/m67 >build/m67/log
blender --disable-autoexec -b build/m67/Batmobile-V67-study.blend -t 6 --python-exit-code 1 --python cad/study67/check.py >>build/m67/log
for n in 66 67; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study67/section.py >>build/m67/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study67/review.py -- build/m67
done
sh cad/study67/sheet.sh
