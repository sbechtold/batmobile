set -eu
blender --disable-autoexec -b build/m61/Batmobile-V61-study.blend -t 6 --python-exit-code 1 --python cad/study61/angles.py -- build/m61
