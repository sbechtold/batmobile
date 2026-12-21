set -eu
blender -b old/Batmobile-V95-assembly.blend -t 5 --python-exit-code 1 -P cad/ride97/render.py
python cad/ride97/collisions.py
python cad/ride97/drop.py
