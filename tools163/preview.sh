set -e
blender -b -t 10 --python-exit-code 1 -P tools163/render.py -- "${@:-163}"
bash tools163/compare.sh
