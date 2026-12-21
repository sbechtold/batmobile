set -eu
mkdir -p build/m75
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study75/model.py -- build/m75
blender --disable-autoexec -b build/m75/Batmobile-V75-study.blend -t 6 --python-exit-code 1 -P cad/study75/review.py -- build/m75
blender --disable-autoexec -b build/m75/Batmobile-V75-study.blend -t 6 --python-exit-code 1 -P cad/study75/check.py
sh cad/study75/sheet.sh
