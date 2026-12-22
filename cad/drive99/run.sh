set -eu
d=build/m99
c=cad/drive99
mkdir -p "$d" print
python $c/build.py >$d/build.log
python $c/sweep.py >$d/sweep.log &
s=$!
python $c/mesh.py >$d/mesh.log &
m=$!
python $c/play.py >$d/play.log
blender -b v98/Batmobile-V98-assembly.blend -t 4 --python-exit-code 1 -P $c/render.py
wait "$m"
wait "$s"
blender -b v98/Batmobile-V98-assembly.blend -t 4 --python-exit-code 1 -P $c/export.py
python $c/assembly.py >$d/assembly.log
sh $c/views.sh
