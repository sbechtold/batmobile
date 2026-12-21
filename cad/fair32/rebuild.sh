#!/bin/sh
set -eu
sh cad/form31/rebuild.sh
D=build/m32
P=cad/fair32
mkdir -p "$D"
cp -r build/m31/axles build/m31/rim.* build/m31/tire.* build/m31/front-tire.* build/m31/chassis.stl "$D/"
for f in stl step; do cp "build/m31/Batmobile-V31-chassis.$f" "$D/Batmobile-V32-chassis.$f"; done
python "$P/skin.py"
python "$P/loft.py"
probe(){
 blender -b -t 4 --python-exit-code 1 --python "$P/overlap.py" -- "$D/Batmobile-V32-shell.stl"
}
for pass in 1 2 3 4 5 6; do
 rm -f "$D/contacts.npy"
 if probe; then break; fi
 test -f "$D/contacts.npy"
 python "$P/local.py"
done
probe
python "$P/check.py"
python "$P/sections.py"
sha256sum -c evidence/v32.sha256
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- "$D"
sh "$P/sheet.sh"
python "$P/package.py"
