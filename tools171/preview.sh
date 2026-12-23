set -e
blender -b -t 10 --python-exit-code 1 -P tools171/render.py -- "${@:-171}"
bash tools171/compare.sh
