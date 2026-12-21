set -eu
photo=$(realpath "$1")
frontref=$(realpath "$2")
topref=$(realpath "$3")
cd build/m41
banner(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 1720x62 -gravity center "caption:$1" miff:-
}
banner '01     /     Reference photograph' >a.miff
banner '02     /     V41 shell study     •     Orthographic side view' >b.miff
banner '03     /     Gold line follows the photo     •     Aligned by wheelbase and road height' >c.miff
convert "$photo" -crop 1763x466+77+597 +repage -resize 1720x455! ref.png
convert side.png -fill none -stroke '#ffcc62' -strokewidth 3 -draw "polyline $(cat trace.txt)" trace.png
convert a.miff ref.png b.miff side.png c.miff trace.png -append -quality 94 Batmobile-V41-profile.jpg
for view in ref side trace; do
 convert "$view.png" -crop 490x265+74+180 +repage -resize 1116x604 "$view-crop.png"
done
convert -background '#14202b' -gravity center ref-crop.png -size 1116x8 xc:'#14202b' side-crop.png -size 1116x8 xc:'#14202b' trace-crop.png -append -quality 96 Batmobile-V41-nose.jpg
banner 'V41     /     Front and three-quarter mesh views' >d.miff
convert d.miff \( front.png -resize 1720x \) -size 1720x10 xc:'#14202b' \( quarter.png -resize 1720x \) -append -quality 93 Batmobile-V41-front.jpg
label(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 23 -size 1100x54 -gravity center "caption:$1" miff:-
}
label '01   /   Walkaround frame' >r.miff
label '02   /   V41   •   Perspective mesh render' >p.miff
convert r.miff \( "$frontref" -resize 1100x \) p.miff \( perspective.png -resize 1100x \) -append -quality 96 Batmobile-V41-comparison.jpg
if test -e old.txt; then
 banner 'V41     /     Side elevation     •     Gold shows the V40 upper silhouette' >old.miff
 convert side.png -fill none -stroke '#ffcc62' -strokewidth 2 -draw "polyline $(cat old.txt)" overlay.png
 convert old.miff overlay.png -append -quality 95 Batmobile-V41-side.jpg
fi
label '01   /   Overhead reference' >t.miff
label '02   /   V41   •   Orthographic plan' >u.miff
label '03   /   V41   •   Hood and windshield junction' >v.miff
convert t.miff \( "$topref" -crop 489x620+0+580 +repage -rotate 90 -resize 1100x \) u.miff \( plan.png -resize 1100x \) v.miff \( high.png -resize 1100x \) -append -quality 94 Batmobile-V41-plan.jpg
