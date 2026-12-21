set -eu
mkdir -p build/m80
blender --disable-autoexec -b build/m79/Batmobile-V79-study.blend -t 6 --python-exit-code 1 -P cad/study80/model.py -- build/m80
blender --disable-autoexec -b build/m79/Batmobile-V79-study.blend -t 6 --python-exit-code 1 -P cad/study80/review.py -- build/m80
blender --disable-autoexec -b build/m80/Batmobile-V80-study.blend -t 6 --python-exit-code 1 -P cad/study80/review.py -- build/m80
blender --disable-autoexec -b build/m80/Batmobile-V80-study.blend -t 6 --python-exit-code 1 -P cad/study80/check.py
sh cad/study80/sheet.sh
