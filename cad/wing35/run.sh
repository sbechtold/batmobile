set -eu
P=cad/wing35
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m35/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m35
