set -eu
mkdir -p build/m85
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study85/model.py -- build/m85
blender --disable-autoexec -b build/m84/Batmobile-V84-study.blend -t 6 --python-exit-code 1 -P cad/study85/review.py -- build/m85
blender --disable-autoexec -b build/m85/Batmobile-V85-study.blend -t 6 --python-exit-code 1 -P cad/study85/review.py -- build/m85
blender --disable-autoexec -b build/m85/Batmobile-V85-study.blend -t 6 --python-exit-code 1 -P cad/study85/check.py
sh cad/study85/sheet.sh
