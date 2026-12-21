set -eu
mkdir -p build/m45
export TMPDIR=$(realpath build/m45)
blender --disable-autoexec -b "$1" -t 6 --python-exit-code 1 --python cad/study45/refine.py -- build/m45 >build/m45/report.log
cd build/m45
banner(){
 convert -background '#16232e' -fill white -font DejaVu-Sans-Bold -pointsize 24 -size 1260x58 -gravity center "caption:$1" miff:-
}
banner 'V44   /   Previous hood' >old.miff
banner 'V45   /   Revised hood at windshield' >new.miff
convert old.miff before.png new.miff after.png -append -quality 96 Batmobile-V45-cowl.jpg
convert high.png \( side.png -resize 1450x \) \( front.png -resize 1450x \) -append -quality 95 Batmobile-V45-views.jpg
