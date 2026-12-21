set -eu
mkdir -p build/m93
python cad/study93/model.py
(cd build/m93 && python ../../cad/study93/check.py)
python cad/study93/scan.py
blender -b -t 5 --python-exit-code 1 -P cad/study93/intersections.py
blender -b build/m92/Batmobile-V92-fit-study.blend -t 6 --python-exit-code 1 -P cad/study93/view.py
sh cad/study93/sheet.sh
