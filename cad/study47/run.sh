set -eu
mkdir -p build/m47
export TMPDIR=$(realpath build/m47)
blender --disable-autoexec -b "$1" -t 6 --python-exit-code 1 --python cad/study47/refine.py -- build/m47 >build/m47/report.log
cd build/m47
banner(){
 convert -background '#16232e' -fill white -font DejaVu-Sans-Bold -pointsize 24 -size 1260x58 -gravity center "caption:$1" miff:-
}
banner 'V46   /   Raised covers' >old.miff
banner 'V47   /   Flush covers and recessed vents' >new.miff
convert old.miff before.png new.miff after.png -append -quality 96 Batmobile-V47-panels.jpg
convert high.png \( side.png -resize 1450x \) \( front.png -resize 1450x \) -append -quality 95 Batmobile-V47-views.jpg
