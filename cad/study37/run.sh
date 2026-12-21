set -eu
P=cad/study37
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m37/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m37
convert build/m37/side.png -quality 94 evidence/Batmobile-V37-side.jpg
