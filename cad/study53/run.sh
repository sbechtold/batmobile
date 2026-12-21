set -eu
mkdir -p build/m53
export TMPDIR=$(realpath build/m53)
blender --disable-autoexec -b build/m52/Batmobile-V52-study.blend -t 6 --python-exit-code 1 --python cad/study53/model.py -- build/m53 >build/m53/log
