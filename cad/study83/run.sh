set -eu
mkdir -p build/m83
blender --disable-autoexec -b build/m82/Batmobile-V82-study.blend -t 6 --python-exit-code 1 -P cad/study83/model.py -- build/m83
blender --disable-autoexec -b build/m82/Batmobile-V82-study.blend -t 6 --python-exit-code 1 -P cad/study83/review.py -- build/m83
blender --disable-autoexec -b build/m83/Batmobile-V83-study.blend -t 6 --python-exit-code 1 -P cad/study83/review.py -- build/m83
blender --disable-autoexec -b build/m83/Batmobile-V83-study.blend -t 6 --python-exit-code 1 -P cad/study83/check.py
sh cad/study83/sheet.sh
