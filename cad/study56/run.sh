set -eu
mkdir -p build/m56
export TMPDIR=$(realpath build/m56)
blender --disable-autoexec -b build/m55/Batmobile-V55-study.blend -t 6 --python-exit-code 1 --python cad/study56/model.py -- build/m56 >build/m56/log
blender --disable-autoexec -b build/m56/Batmobile-V56-study.blend -t 6 --python-exit-code 1 --python cad/study56/check.py >>build/m56/log
