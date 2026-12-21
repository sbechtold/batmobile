set -eu
mkdir -p build/m59
export TMPDIR=$(realpath build/m59)
blender --disable-autoexec -b build/m57/Batmobile-V57-study.blend -t 6 --python-exit-code 1 --python cad/study59/model.py -- build/m59 >build/m59/log
blender --disable-autoexec -b build/m59/Batmobile-V59-study.blend -t 6 --python-exit-code 1 --python cad/study59/check.py >>build/m59/log
