set -eu
export PYTHONDONTWRITEBYTECODE=1
mkdir -p build/m90
blender -b -t 5 --python-exit-code 1 -P cad/study90/scan.py
cd build/m90
python -u ../../cad/study90/base.py
python -u ../../cad/study90/model.py
python -u ../../cad/study90/check.py
cd ../..
blender -b -t 5 --python-exit-code 1 -P cad/study90/intersections.py
sh cad/study90/view.sh V89
sh cad/study90/view.sh V90
sh cad/study90/sheet.sh
