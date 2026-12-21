set -eu
mkdir -p build/m76
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study76/model.py -- build/m76
blender --disable-autoexec -b build/m75/Batmobile-V75-study.blend -t 6 --python-exit-code 1 -P cad/study76/review.py -- build/m76
blender --disable-autoexec -b build/m76/Batmobile-V76-study.blend -t 6 --python-exit-code 1 -P cad/study76/review.py -- build/m76
blender --disable-autoexec -b build/m76/Batmobile-V76-study.blend -t 6 --python-exit-code 1 -P cad/study76/check.py
sh cad/study76/sheet.sh
