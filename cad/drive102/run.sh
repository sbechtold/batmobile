set -eu
d=build/m102
c=cad/drive102
mkdir -p "$d" print
test -f build/m99/V99-compound-7T.stl || python cad/drive99/build.py
python $c/build.py >$d/build.log
python $c/width.py >$d/width.log
python $c/sweep.py >$d/sweep.log &
s=$!
python $c/mesh.py >$d/mesh.log &
m=$!
python $c/play.py >$d/play.log
python $c/contact.py >$d/contact.log
wait "$m"
wait "$s"
blender -b v98/Batmobile-V98-assembly.blend -t 4 --python-exit-code 1 -P $c/export.py
python $c/assembly.py >$d/assembly.log
sh $c/views.sh
