set -eu
mkdir -p build/m50
export TMPDIR=$(realpath build/m50)
blender --disable-autoexec -b build/m48/Batmobile-V48-study.blend -t 6 --python-exit-code 1 --python cad/study50/rear.py -- build/m50 >build/m50/log
sh cad/study50/compare.sh "$1"
