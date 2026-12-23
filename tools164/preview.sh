set -e
blender -b -t 10 --python-exit-code 1 -P tools164/render.py -- "${@:-164}"
bash tools164/compare.sh
