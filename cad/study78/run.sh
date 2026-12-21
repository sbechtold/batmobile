set -eu
mkdir -p build/m78
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study78/model.py -- build/m78
blender --disable-autoexec -b build/m77/Batmobile-V77-study.blend -t 6 --python-exit-code 1 -P cad/study78/review.py -- build/m78
blender --disable-autoexec -b build/m78/Batmobile-V78-study.blend -t 6 --python-exit-code 1 -P cad/study78/review.py -- build/m78
blender --disable-autoexec -b build/m78/Batmobile-V78-study.blend -t 6 --python-exit-code 1 -P cad/study78/check.py
sh cad/study78/sheet.sh
