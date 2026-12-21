set -eu
mkdir -p build/m62
export TMPDIR=$(realpath build/m62)
blender --disable-autoexec -b build/m61/Batmobile-V61-study.blend -t 6 --python-exit-code 1 --python cad/study62/model.py -- build/m62 >build/m62/log
blender --disable-autoexec -b build/m62/Batmobile-V62-study.blend -t 6 --python-exit-code 1 --python cad/study62/check.py >>build/m62/log
