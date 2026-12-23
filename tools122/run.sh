set -e
mkdir -p out122
python tools122/tire.py front >out122/front.log &
pid=$!
python tools122/tire.py rear >out122/rear.log
wait $pid
python tools122/mesh.py >out122/meshlog
blender -b -t 9 -P tools122/render.py >out122/rlog &
pid=$!
python tools122/check.py >out122/clear
wait $pid
python tools122/wheels.py >out122/wheelslog
blender -b out/V118.blend -P tools122/assembly.py >out122/assemblylog
xz -kf out122/{V122-*.stl,*-tire.step}
cat out122/{front.log,rear.log,meshlog,clear,wheelslog} >tools122/results.txt
sha256sum out122/{V122-*.stl,*-tire.step,Wheel-options/*} >>tools122/results.txt
python tools122/land.py >>tools122/results.txt
