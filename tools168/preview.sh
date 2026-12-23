set -e
blender -b -t 10 --python-exit-code 1 -P tools168/render.py -- "${@:-168}"
bash tools168/compare.sh
