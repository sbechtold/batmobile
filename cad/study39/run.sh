set -eu
P=cad/study39
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m39/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m39
convert build/m39/side.png -quality 94 evidence/Batmobile-V39-side.jpg
