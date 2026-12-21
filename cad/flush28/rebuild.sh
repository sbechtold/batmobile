#!/bin/sh
set -eu
python tools/rebuild.py shell --check
python cad/flush28/axles.py
python cad/flush28/build.py
blender -b -t 6 --python-exit-code 1 --python cad/flush28/shell.py
python cad/flush28/finish.py
python cad/flush28/check.py
python cad/flush28/mechanics.py
sha256sum -c evidence/v28.sha256
blender -b -t 6 --python-exit-code 1 --python cad/flush28/render.py -- build/m28
sh cad/flush28/sheet.sh
python cad/flush28/package.py
