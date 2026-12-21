#!/bin/sh
set -eu
D=build/m31
P=cad/form31
mkdir -p "$D"
cp -r build/m30/axles build/m30/chassis.stl build/m30/rim.* build/m30/tire.* build/m30/front-tire.* "$D/"
for ext in stl step; do cp "build/m30/Batmobile-V30-chassis.$ext" "$D/Batmobile-V31-chassis.$ext"; done
if [ ! -f "$D/sub.stl" ]; then python "$P/dense.py"; fi
python "$P/form.py"
resolve(){
for j in 1 2 3 4 5 6 7 8; do
 rm -f "$D/contacts.npy"
 if blender -b -t 5 --python-exit-code 1 --python "$P/overlap.py" -- "$D/Batmobile-V31-shell.stl"; then return 0; fi
 test -f "$D/contacts.npy"
 python "$P/local.py"
done
exit 1
}
resolve
python "$P/outline.py"
resolve
