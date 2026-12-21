set -eu
python cad/fit92/parts.py
python cad/fit92/clearance.py build/m91/Batmobile-V91-exterior-proof.stl
python cad/fit92/section.py
blender -b -t 5 --python-exit-code 1 -P cad/fit92/render.py
sh cad/fit92/sheet.sh
blender -b build/m92/Batmobile-V92-fit-study.blend --python-exit-code 1 -P cad/fit92/verify.py
