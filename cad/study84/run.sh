set -eu
mkdir -p build/m84
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study84/model.py -- build/m84
blender --disable-autoexec -b build/m83/Batmobile-V83-study.blend -t 6 --python-exit-code 1 -P cad/study84/review.py -- build/m84
blender --disable-autoexec -b build/m84/Batmobile-V84-study.blend -t 6 --python-exit-code 1 -P cad/study84/review.py -- build/m84
blender --disable-autoexec -b build/m84/Batmobile-V84-study.blend -t 6 --python-exit-code 1 -P cad/study84/check.py
sh cad/study84/sheet.sh
