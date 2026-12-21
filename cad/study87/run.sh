set -eu
export PYTHONDONTWRITEBYTECODE=1
mkdir -p build/m87
cd build/m87
python ../../cad/study87/build.py
python ../../cad/study87/reduce.py
python ../../cad/study87/check.py
cd ../..
blender -b -t 4 --python-exit-code 1 -P cad/study87/inspect_mesh.py
for v in V86 V87; do
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/study87/render.py -- "$v" build/m87
done
cd build/m87
montage -label 'V86    /    Fin root' Batmobile-V86-inside.png -label 'V87    /    Fin root' Batmobile-V87-inside.png -label 'V86    /    Outer ribs' Batmobile-V86-outside.png -label 'V87    /    Outer ribs' Batmobile-V87-outside.png -label 'V86    /    Pipe recess' Batmobile-V86-pipes.png -label 'V87    /    Shallow relief' Batmobile-V87-pipes.png -font DejaVu-Sans-Bold -pointsize 25 -fill white -background '#202329' -tile 2x -geometry 1020x574+6+12 -quality 95 Batmobile-V87-details.jpg
montage Batmobile-V87-front.png Batmobile-V87-rear.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V87-car.jpg
