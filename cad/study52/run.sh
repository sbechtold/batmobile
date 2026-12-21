set -eu
mkdir -p build/m52
export TMPDIR=$(realpath build/m52)
blender --disable-autoexec -b build/m51/Batmobile-V51-study.blend -t 6 --python-exit-code 1 --python cad/study52/model.py -- build/m52 >build/m52/log
