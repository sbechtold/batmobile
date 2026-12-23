set -e
blender -b -t 10 --python-exit-code 1 -P tools169/render.py -- "${@:-169}"
bash tools169/compare.sh
