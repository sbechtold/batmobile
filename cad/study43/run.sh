set -eu
P=cad/study43
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m43/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m43
convert build/m43/high.png \( build/m43/side.png -resize 1320x \) -append -quality 91 evidence/Batmobile-V43-side.jpg
