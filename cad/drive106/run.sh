set -eu
python build.py
python mesh.py >mesh.log
python play.py >play.log
python contact.py >contact.log
blender -b Batmobile-V98-assembly.blend --python-exit-code 1 -P export.py
python assembly.py >assembly.log
python plate.py
bash init.sh
bash test.sh
bash report.sh
