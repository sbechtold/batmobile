set -e
blender -b -t 10 --python-exit-code 1 -P tools165/render.py -- "${@:-165}"
bash tools165/compare.sh
