set -eu
python cad/cavity98/shell.py
(cd build/m98 && python ../../cad/cavity98/check.py)
blender -b -t 5 --python-exit-code 1 -P cad/cavity98/intersections.py
