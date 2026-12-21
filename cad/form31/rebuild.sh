#!/bin/sh
set -eu
sh cad/profile30/rebuild.sh
sh cad/form31/build.sh
python cad/form31/check.py
python cad/form31/measure.py
sha256sum -c evidence/v31.sha256
blender -b -t 6 --python-exit-code 1 --python cad/form31/render.py -- build/m31
sh cad/form31/sheet.sh
python cad/form31/package.py
