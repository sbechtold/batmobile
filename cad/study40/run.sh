set -eu
P=cad/study40
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m40/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m40
convert build/m40/perspective.png \( build/m40/side.png -resize 1320x \) -append -quality 91 evidence/Batmobile-V40-side.jpg
