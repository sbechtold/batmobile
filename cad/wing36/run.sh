set -eu
P=cad/wing36
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m36/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m36
