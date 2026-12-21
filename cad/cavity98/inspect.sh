set -eu
blender -b v97/Batmobile-V97-assembly.blend -t 5 --python-exit-code 1 -P cad/cavity98/render.py
python cad/cavity98/collisions.py
python cad/cavity98/drop.py
