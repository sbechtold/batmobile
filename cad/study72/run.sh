set -eu
mkdir -p build/m72
export TMPDIR=$(realpath build/m72)
blender --disable-autoexec -b build/m71/Batmobile-V71-study.blend -t 6 --python-exit-code 1 --python cad/study72/model.py -- build/m72 >build/m72/log
blender --disable-autoexec -b build/m72/Batmobile-V72-study.blend -t 6 --python-exit-code 1 --python cad/study72/check.py >>build/m72/log
for n in 71 72; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study72/section.py >>build/m72/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study72/review.py -- build/m72
done
sh cad/study72/sheet.sh
