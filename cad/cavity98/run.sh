set -eu
echo "4718d080b15ff676a9761a03d17540c21f4c897ab4ad632c4fb8aa8da1cd7610  Batmobile-V97-complete.zip" | sha256sum -c -
mkdir v97
unzip -q Batmobile-V97-complete.zip -d v97
D=build/m98
C=cad/cavity98
mkdir -p build/m97 old/CAD old/Mechanics
mkdir "$D"
cp v97/CAD/*.step old/CAD/
cp v97/Mechanics/bi-cone-wide-18T.stl old/Mechanics/
cp v97/CAD/chassis-bed.step build/m97/
sh $C/mesh.sh >$D/mesh.log
sh $C/retest.sh
python $C/clear.py >$D/clear.log
blender -b -t 4 --python-exit-code 1 -P $C/exterior.py >$D/exterior.log
python cad/ride97/roll.py v97/Mechanics/compound-10T.stl >$D/roll.log
python cad/ride97/rotation.py >$D/rotation.log
python cad/ride97/seat.py >>$D/rotation.log
sh $C/views.sh
python $C/package.py
