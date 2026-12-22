set -e
python setup.py
./squashfs-root/AppRun --arrange 0 --orient 0 --slice 1 --export-3mf test.3mf H2D-PETG-V102-V105.3mf >testlog 2>&1
tail -10 testlog|cut -c1-250
unzip -p test.3mf Metadata/plate_1.gcode >test.gcode
