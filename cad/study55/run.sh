set -eu
mkdir -p build/m55
export TMPDIR=$(realpath build/m55)
blender --disable-autoexec -b build/m54/Batmobile-V54-study.blend -t 6 --python-exit-code 1 --python cad/study55/model.py -- build/m55 >build/m55/log
blender --disable-autoexec -b build/m55/Batmobile-V55-study.blend -t 6 --python-exit-code 1 --python cad/study55/check.py >>build/m55/log
