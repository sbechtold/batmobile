set -eu
C=cad/cavity98
D=build/m98
sh $C/inspect.sh >$D/fit.log
blender -b $D/Batmobile-V98-assembly.blend -t 5 --python-exit-code 1 -P $C/verify.py >$D/verify.log
blender -b -t 5 --python-exit-code 1 -P $C/wheels.py >$D/wheels.log
