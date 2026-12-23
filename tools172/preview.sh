set -e
blender -b -t 10 --python-exit-code 1 -P tools172/render.py -- "${@:-172}"
bash tools172/compare.sh
