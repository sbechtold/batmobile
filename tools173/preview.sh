set -e
blender -b -t 10 --python-exit-code 1 -P tools173/render.py -- "${@:-173}"
bash tools173/compare.sh
