set -e
blender -b -t 10 --python-exit-code 1 -P tools166/render.py -- "${@:-166}"
bash tools166/compare.sh
