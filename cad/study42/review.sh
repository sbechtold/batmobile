set -eu
photo=$(realpath "$1")
previous=$(realpath build/m41/high.png)
cd build/m42
label(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 25 -size 1100x58 -gravity center "caption:$1" miff:-
}
label 'Overhead reference' >t.miff
label 'V42    /    Hood and wing junction' >u.miff
label 'V41    /    Previous hood' >v.miff
convert t.miff \( "$photo" -crop 489x620+0+580 +repage -rotate 90 -resize 1100x \) u.miff \( plan.png -resize 1100x \) -append -quality 96 Batmobile-V42-plan.jpg
convert v.miff \( "$previous" -resize 1100x \) u.miff \( high.png -resize 1100x \) -append -quality 96 Batmobile-V42-comparison.jpg
convert side.png -fill none -stroke '#ffcc62' -strokewidth 2 -draw "polyline $(cat old.txt)" overlay.png
convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 1720x62 -gravity center 'caption:V42    /    Gold traces the V41 upper silhouette' overlay.png -append -quality 96 Batmobile-V42-side.jpg
