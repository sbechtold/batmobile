set -eu
mkdir -p build/m57
export TMPDIR=$(realpath build/m57)
blender --disable-autoexec -b build/m56/Batmobile-V56-study.blend -t 6 --python-exit-code 1 --python cad/study57/model.py -- build/m57 >build/m57/log
blender --disable-autoexec -b build/m57/Batmobile-V57-study.blend -t 6 --python-exit-code 1 --python cad/study57/check.py >>build/m57/log
