set -eu
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/review86/views.py -- build/full86
bash cad/review86/sheet.sh
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/review86/extract.py
g++ -O3 cad/review86/grid.cpp -o build/full86/grid
cd build/full86
./grid <body.raw >shell.raw
python ../../cad/review86/proof.py
python ../../cad/review86/reduce.py
python ../../cad/review86/check.py
cd ../..
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/review86/stlviews.py -- build/full86
cd build/full86
montage Batmobile-V86-STL-front.png Batmobile-V86-STL-rear.png Batmobile-V86-STL-base.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V86-STL.jpg
