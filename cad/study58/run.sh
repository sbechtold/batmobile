set -eu
mkdir -p build/m58
export TMPDIR=$(realpath build/m58)
blender --disable-autoexec -b build/m57/Batmobile-V57-study.blend -t 6 --python-exit-code 1 --python cad/study58/model.py -- build/m58 >build/m58/log
blender --disable-autoexec -b build/m58/Batmobile-V58-study.blend -t 6 --python-exit-code 1 --python cad/study58/check.py >>build/m58/log
