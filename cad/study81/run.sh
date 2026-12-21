set -eu
mkdir -p build/m81
blender --disable-autoexec -b build/m79/Batmobile-V79-study.blend -t 6 --python-exit-code 1 -P cad/study81/model.py -- build/m81
blender --disable-autoexec -b build/m80/Batmobile-V80-study.blend -t 6 --python-exit-code 1 -P cad/study81/review.py -- build/m81
blender --disable-autoexec -b build/m81/Batmobile-V81-study.blend -t 6 --python-exit-code 1 -P cad/study81/review.py -- build/m81
blender --disable-autoexec -b build/m81/Batmobile-V81-study.blend -t 6 --python-exit-code 1 -P cad/study81/check.py
sh cad/study81/sheet.sh
