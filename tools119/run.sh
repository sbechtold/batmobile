set -e
mkdir -p out119
python tools119/rim.py >out119/rimlog
python tools119/check.py >out119/check
blender -b -t 10 -P tools119/rimview.py >out119/renderlog &
pid=$!
python tools119/wheels.py >out119/wheelslog
blender -b out/V118.blend -P tools119/assembly.py >out119/assemblylog
wait $pid
blender -b -t 10 -P tools119/front.py >out119/frontlog
xz -kf out/V119-rim-x4.{step,stl}
cat out119/{rimlog,check,wheelslog} > tools119/results.txt
sha256sum out/V119-rim-x4.{stl,step} out119/Wheel-options/* >> tools119/results.txt
