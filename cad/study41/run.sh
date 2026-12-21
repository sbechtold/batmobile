set -eu
P=cad/study41
g++ -O3 -ffast-math -fopenmp -shared -fPIC "$P/body.cpp" -o build/m41/body.so
python "$P/build.py" "$1" "$2"
blender -b -t 6 --python-exit-code 1 --python "$P/render.py" -- build/m41
convert build/m41/perspective.png \( build/m41/side.png -resize 1320x \) -append -quality 91 evidence/Batmobile-V41-side.jpg
