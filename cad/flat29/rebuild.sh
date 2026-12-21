#!/bin/sh
set -eu
# From the checkout root. The V28 assembly and V26 parent are required inputs.
sh cad/flush28/rebuild.sh
mkdir -p build/m29
cp -r build/m28/axles build/m28/chassis.stl build/m28/Batmobile-V28-chassis.* build/m29/
python cad/flat29/frame.py
blender -b -t 6 --python-exit-code 1 --python cad/flat29/shell.py
python cad/flat29/finish.py
python cad/flat29/wheels.py
python cad/flat29/check.py
sha256sum -c evidence/v29.sha256
blender -b -t 6 --python-exit-code 1 --python cad/flat29/render.py -- build/m29
sh cad/flat29/sheet.sh
python cad/flat29/package.py
