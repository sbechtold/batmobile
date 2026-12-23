set -e
mkdir -p out118
python tools118/rim.py >out118/rimlog
python tools118/check.py >out118/check
blender -b -t 10 -P tools118/rimview.py >out118/renderlog &
pid=$!
python tools118/wheels.py >out118/wheelslog
blender -b out/V117.blend -P tools118/assembly.py >out118/assemblylog
wait $pid
xz -kf out/V118-rim-x4.{step,stl}
cat out118/{rimlog,check,wheelslog} > tools118/results.txt
sha256sum out/V118-rim-x4.{stl,step} out118/Wheel-options/* >> tools118/results.txt
