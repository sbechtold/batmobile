set -eu
photo=$(realpath "$1")
cd build/m38
banner(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 1720x62 -gravity center "caption:$1" miff:-
}
banner '01     /     Reference photograph' >a.miff
banner '02     /     V38 shell study     •     Orthographic side view' >b.miff
banner '03     /     Gold line follows the photo     •     Aligned by wheelbase and road height' >c.miff
convert "$photo" -crop 1763x466+77+597 +repage -resize 1720x455! ref.png
convert side.png -fill none -stroke '#ffcc62' -strokewidth 3 -draw "polyline $(cat trace.txt)" trace.png
convert a.miff ref.png b.miff side.png c.miff trace.png -append -quality 94 Batmobile-V38-profile.jpg
for view in ref side trace; do
 convert "$view.png" -crop 558x185+710+51 +repage -resize 1116x370 "$view-crop.png"
done
convert -background '#14202b' -gravity center ref-crop.png -size 1116x8 xc:'#14202b' side-crop.png -size 1116x8 xc:'#14202b' trace-crop.png -append -quality 96 Batmobile-V38-cockpit.jpg
