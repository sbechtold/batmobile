set -eu
mkdir -p build/m60
export TMPDIR=$(realpath build/m60)
blender --disable-autoexec -b build/m59/Batmobile-V59-study.blend -t 6 --python-exit-code 1 --python cad/study60/model.py -- build/m60 >build/m60/log
blender --disable-autoexec -b build/m60/Batmobile-V60-study.blend -t 6 --python-exit-code 1 --python cad/study60/check.py >>build/m60/log
