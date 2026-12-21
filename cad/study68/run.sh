set -eu
mkdir -p build/m68
export TMPDIR=$(realpath build/m68)
blender --disable-autoexec -b build/m67/Batmobile-V67-study.blend -t 6 --python-exit-code 1 --python cad/study68/model.py -- build/m68 >build/m68/log
blender --disable-autoexec -b build/m68/Batmobile-V68-study.blend -t 6 --python-exit-code 1 --python cad/study68/check.py >>build/m68/log
for n in 67 68; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study68/section.py >>build/m68/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study68/review.py -- build/m68
done
sh cad/study68/sheet.sh
