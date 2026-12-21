set -eu
mkdir -p build/m82
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study82/model.py -- build/m82
blender --disable-autoexec -b build/m81/Batmobile-V81-study.blend -t 6 --python-exit-code 1 -P cad/study82/review.py -- build/m82
blender --disable-autoexec -b build/m82/Batmobile-V82-study.blend -t 6 --python-exit-code 1 -P cad/study82/review.py -- build/m82
blender --disable-autoexec -b build/m82/Batmobile-V82-study.blend -t 6 --python-exit-code 1 -P cad/study82/check.py
sh cad/study82/sheet.sh
