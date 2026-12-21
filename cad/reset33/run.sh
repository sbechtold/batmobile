set -eu
P=cad/reset33
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m33/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m33
