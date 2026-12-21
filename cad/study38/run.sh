set -eu
P=cad/study38
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m38/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m38
convert build/m38/side.png -quality 94 evidence/Batmobile-V38-side.jpg
