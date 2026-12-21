set -eu
export PYTHONDONTWRITEBYTECODE=1
mkdir -p build/m89
(cd build/m89 && python ../../cad/study89/model.py)
blender -b -t 5 --python-exit-code 1 -P cad/study89/fair.py
(cd build/m89 && python ../../cad/study89/write.py && python ../../cad/study89/check.py)
blender -b -t 5 --python-exit-code 1 -P cad/study89/intersections.py
sh cad/study89/view.sh V89
sh cad/study89/view.sh V88
sh cad/study89/sheet.sh
(cd build/m89 && python ../../cad/study89/verify.py)
