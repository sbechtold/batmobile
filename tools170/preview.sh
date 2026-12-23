set -e
blender -b -t 10 --python-exit-code 1 -P tools170/render.py -- "${@:-170}"
bash tools170/compare.sh
