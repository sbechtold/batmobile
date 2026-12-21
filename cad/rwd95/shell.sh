set -eu
python -u cad/rwd95/shell.py
(cd build/m95 && python -u ../../cad/rwd95/check.py)
blender -b -t 5 --python-exit-code 1 -P cad/rwd95/intersections.py
