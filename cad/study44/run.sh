set -eu
mkdir -p build/m44
python cad/study44/sections.py "$1" >build/m44/sections.txt
blender -b -t 6 --python-exit-code 1 --python cad/study44/render.py -- "$1" build/m44
sh cad/study44/review.sh
