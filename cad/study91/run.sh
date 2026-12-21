set -eu
mkdir -p build/m91
cd build/m91
python -u ../../cad/study91/model.py
python -u ../../cad/study91/check.py
cd ../..
blender -b -t 5 --python-exit-code 1 -P cad/study91/intersections.py
sh cad/study91/view.sh V90
sh cad/study91/view.sh V91
sh cad/study91/sheet.sh
