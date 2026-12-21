set -eu
mkdir -p build/m88
cd build/m88
python ../../cad/study88/model.py
python ../../cad/study88/check.py
cd ../..
blender -b -t 4 --python-exit-code 1 -P cad/study88/inspect_mesh.py
for v in V88 V87; do
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/study88/render.py -- "$v" build/m88
done
cd build/m88
montage -label 'V87    /    Four spines' Batmobile-V87-profile.png -label 'V88    /    Three spines' Batmobile-V88-profile.png -label 'V87    /    Outer face' Batmobile-V87-outside.png -label 'V88    /    Outer face' Batmobile-V88-outside.png -label 'V87    /    Inner face' Batmobile-V87-inside.png -label 'V88    /    Inner face' Batmobile-V88-inside.png -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 960x640+6+12 -quality 95 Batmobile-V88-fins.jpg
montage Batmobile-V88-rear.png Batmobile-V88-front.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V88-car.jpg
