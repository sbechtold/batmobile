#!/bin/sh
set -eu
sh cad/flat29/rebuild.sh
D=build/m30
P=cad/profile30
mkdir -p "$D"
cp -r build/m29/axles build/m29/rim.* build/m29/tire.* "$D/"
python "$P/build.py"
python "$P/mechanics.py"
python "$P/tire.py"
python "$P/frame.py"
blender -b -t 6 --python-exit-code 1 --python "$P/join.py"
for script in finish refine shape repair fair; do python "$P/$script.py"; done
probe(){
 blender -b -t 4 --python-exit-code 1 --python "$P/overlap.py" -- "$D/Batmobile-V30-shell.stl"
}
rm -f "$D/contacts.npy"
probe || test -f "$D/contacts.npy"
python "$P/guard.py"
for i in 1 2 3 4 5; do
 rm -f "$D/contacts.npy"
 if probe; then break; fi
 test -f "$D/contacts.npy"
 python "$P/guard.py" repeat
done
probe
python "$P/check.py"
python "$P/layout.py"
sha256sum -c evidence/v30.sha256
blender -b -t 5 --python-exit-code 1 --python "$P/render.py" -- "$D"
sh "$P/sheet.sh"
python "$P/package.py"
