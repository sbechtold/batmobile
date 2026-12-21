set -eu
mkdir -p build/m65
export TMPDIR=$(realpath build/m65)
blender --disable-autoexec -b build/m64/Batmobile-V64-study.blend -t 6 --python-exit-code 1 --python cad/study65/model.py -- build/m65 >build/m65/log
blender --disable-autoexec -b build/m65/Batmobile-V65-study.blend -t 6 --python-exit-code 1 --python cad/study65/check.py >>build/m65/log
for n in 64 65; do
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study65/section.py >>build/m65/log
 blender --disable-autoexec -b build/m$n/Batmobile-V$n-study.blend -t 6 --python-exit-code 1 -P cad/study65/review.py -- build/m65
done
