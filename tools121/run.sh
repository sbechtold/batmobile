set -e
mkdir -p out121
python tools121/tire.py front >out121/front.log &
pid=$!
python tools121/tire.py rear >out121/rear.log
wait $pid
python tools121/mesh.py >out121/meshlog
blender -b -t 9 -P tools121/render.py >out121/rlog &
pid=$!
python tools121/check.py >out121/clear
wait $pid
python tools121/wheels.py >out121/wheelslog
blender -b out/V118.blend -P tools121/assembly.py >out121/assemblylog
xz -kf out121/{V121-*.stl,*-tire.step}
cat out121/{front.log,rear.log,meshlog,clear,wheelslog} >tools121/results.txt
sha256sum out121/{V121-*.stl,*-tire.step,Wheel-options/*} >>tools121/results.txt
python tools121/land.py >>tools121/results.txt
python tools121/proof.py >out121/proof
python tools121/letters.py >out121/letters
xz -kf out121/V121-letter-test.stl
cat out121/proof out121/letters >>tools121/results.txt
sha256sum out121/V121-letter-test.stl >>tools121/results.txt
