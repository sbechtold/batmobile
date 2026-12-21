set -eu
P=cad/wing36
D=build/m36
mkdir -p "$D"
if ! test -e build/m30/chassis.stl; then sh cad/profile30/rebuild.sh; fi
cp -r build/m30/axles build/m30/chassis.stl build/m30/rim.* build/m30/tire.* build/m30/front-tire.* "$D/"
for ext in stl step; do cp "build/m30/Batmobile-V30-chassis.$ext" "$D/Batmobile-V36-chassis.$ext"; done
sh "$P/run.sh" .24 1
python "$P/check.py"
python "$P/profiles.py"
python "$P/outlines.py"
sha256sum -c evidence/v36.sha256
sh "$P/sheet.sh"
python cad/coarse/roll.py
python cad/coarse/check.py
python cad/coarse/shell.py
python cad/split/check.py
python cad/split/shell.py
python "$P/package.py"
