set -eu
P=cad/study42
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m42/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m42
convert build/m42/high.png \( build/m42/side.png -resize 1320x \) -append -quality 91 evidence/Batmobile-V42-side.jpg
