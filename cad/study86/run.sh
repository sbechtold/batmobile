set -eu
mkdir -p build/m86
blender --disable-autoexec -b build/m85/Batmobile-V85-study.blend -t 6 --python-exit-code 1 -P cad/study86/model.py -- build/m86
blender --disable-autoexec -b build/m85/Batmobile-V85-study.blend -t 6 --python-exit-code 1 -P cad/study86/review.py -- build/m86
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 6 --python-exit-code 1 -P cad/study86/review.py -- build/m86
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 6 --python-exit-code 1 -P cad/study86/check.py
sh cad/study86/sheet.sh
