set -e
mkdir -p out120
python tools120/tire.py front >out120/front.log &
pid=$!
python tools120/tire.py rear >out120/rear.log
wait $pid
python tools120/mesh.py >out120/meshlog
blender -b -t 9 -P tools120/render.py >out120/rlog &
pid=$!
python tools120/check.py >out120/clear
wait $pid
python tools120/wheels.py >out120/wheelslog
blender -b out/V118.blend -P tools120/assembly.py >out120/assemblylog
xz -kf out120/{V120-*.stl,*-tire.step}
cat out120/{front.log,rear.log,meshlog,clear,wheelslog} >tools120/results.txt
sha256sum out120/{V120-*.stl,*-tire.step,Wheel-options/*} >>tools120/results.txt
python tools120/land.py >>tools120/results.txt
