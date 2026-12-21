set -eu
mkdir -p build/m46
export TMPDIR=$(realpath build/m46)
blender --disable-autoexec -b "$1" -t 6 --python-exit-code 1 --python cad/study46/refine.py -- build/m46 >build/m46/report.log
cd build/m46
banner(){
 convert -background '#16232e' -fill white -font DejaVu-Sans-Bold -pointsize 24 -size 1260x58 -gravity center "caption:$1" miff:-
}
banner 'V45   /   Previous hood' >old.miff
banner 'V46   /   Continuous hood and cowl' >new.miff
convert old.miff before.png new.miff after.png -append -quality 96 Batmobile-V46-cowl.jpg
convert high.png \( side.png -resize 1450x \) \( front.png -resize 1450x \) -append -quality 95 Batmobile-V46-views.jpg
