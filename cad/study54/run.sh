set -eu
mkdir -p build/m54
export TMPDIR=$(realpath build/m54)
blender --disable-autoexec -b build/m53/Batmobile-V53-study.blend -t 6 --python-exit-code 1 --python cad/study54/model.py -- build/m54 >build/m54/log
