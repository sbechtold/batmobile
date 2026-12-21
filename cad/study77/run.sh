set -eu
mkdir -p build/m77
blender --disable-autoexec -b build/m73/Batmobile-V73-study.blend -t 6 --python-exit-code 1 -P cad/study77/model.py -- build/m77
blender --disable-autoexec -b build/m76/Batmobile-V76-study.blend -t 6 --python-exit-code 1 -P cad/study77/review.py -- build/m77
blender --disable-autoexec -b build/m77/Batmobile-V77-study.blend -t 6 --python-exit-code 1 -P cad/study77/review.py -- build/m77
blender --disable-autoexec -b build/m77/Batmobile-V77-study.blend -t 6 --python-exit-code 1 -P cad/study77/check.py
sh cad/study77/sheet.sh
