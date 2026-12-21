set -eu
mkdir -p build/m61
export TMPDIR=$(realpath build/m61)
blender --disable-autoexec -b build/m60/Batmobile-V60-study.blend -t 6 --python-exit-code 1 --python cad/study61/model.py -- build/m61 >build/m61/log
blender --disable-autoexec -b build/m61/Batmobile-V61-study.blend -t 6 --python-exit-code 1 --python cad/study61/check.py >>build/m61/log
