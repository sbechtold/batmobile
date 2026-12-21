set -eu
mkdir -p build/m74
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study74/model.py -- build/m74
blender --disable-autoexec -b build/m74/Batmobile-V74-study.blend -t 6 --python-exit-code 1 -P cad/study74/review.py -- build/m74
blender --disable-autoexec -b build/m74/Batmobile-V74-study.blend -t 6 --python-exit-code 1 -P cad/study74/check.py
sh cad/study74/sheet.sh
