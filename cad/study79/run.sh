set -eu
mkdir -p build/m79
blender --disable-autoexec -b build/m78/Batmobile-V78-study.blend -t 6 --python-exit-code 1 -P cad/study79/model.py -- build/m79
blender --disable-autoexec -b build/m78/Batmobile-V78-study.blend -t 6 --python-exit-code 1 -P cad/study79/review.py -- build/m79
blender --disable-autoexec -b build/m79/Batmobile-V79-study.blend -t 6 --python-exit-code 1 -P cad/study79/review.py -- build/m79
blender --disable-autoexec -b build/m79/Batmobile-V79-study.blend -t 6 --python-exit-code 1 -P cad/study79/check.py
sh cad/study79/sheet.sh
