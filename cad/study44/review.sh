set -eu
before=$(realpath build/m43)
cd "${1:-build/m44}"
banner(){
 convert -background '#182632' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 1720x63 -gravity center "caption:$1" miff:-
}
banner 'V43    /    Previous shell' >old.miff
banner 'V44    /    OBJ body with V43 cockpit' >new.miff
banner 'V44    /    Overhead' >plan.miff
convert old.miff "$before/side.png" new.miff side.png plan.miff \( top.png -resize 1720x \) -append -quality 95 Batmobile-V44-profile.jpg
convert front.png \( -size 1452x12 xc:'#182632' \) \( rear.png -resize 1452x \) -append -quality 96 Batmobile-V44-angles.jpg
