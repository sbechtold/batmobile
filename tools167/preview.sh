set -e
blender -b -t 10 --python-exit-code 1 -P tools167/render.py -- "${@:-167}"
bash tools167/compare.sh
