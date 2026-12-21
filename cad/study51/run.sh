set -eu
mkdir -p build/m51
export TMPDIR=$(realpath build/m51)
blender --disable-autoexec -b build/m50/Batmobile-V50-study.blend -t 6 --python-exit-code 1 --python cad/study51/model.py -- build/m51 >build/m51/log
