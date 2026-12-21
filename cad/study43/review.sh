set -eu
photo=$(realpath "$1")
low=$(realpath "$2")
sweep=$(realpath "$3")
edge=$(realpath "$4")
previous=$(realpath build/m42/high.png)
cd build/m43
label(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 25 -size 1100x58 -gravity center "caption:$1" miff:-
}
label 'Overhead reference' >t.miff
label 'V43    /    Hood and wing junction' >u.miff
label 'V42    /    Previous hood' >v.miff
convert t.miff \( "$photo" -background white -gravity NorthWest -extent 489x1230 -crop 489x611+0+619 +repage -rotate 90 -gravity center -extent 611x460 -resize 1100x \) u.miff \( plan.png -resize 1100x \) -append -quality 96 Batmobile-V43-plan.jpg
convert v.miff \( "$previous" -resize 1100x \) u.miff \( high.png -resize 1100x \) -append -quality 96 Batmobile-V43-comparison.jpg
convert side.png -fill none -stroke '#ffcc62' -strokewidth 2 -draw "polyline $(cat old.txt)" overlay.png
convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 1720x62 -gravity center 'caption:V43    /    Gold traces the V42 upper silhouette' overlay.png -append -quality 96 Batmobile-V43-side.jpg
label 'Walkaround stills     /     V43 mesh from similar angles' >w.miff
for view in low sweep edge; do
 case $view in
  low) frame=$low ;;
  sweep) frame=$sweep ;;
  edge) frame=$edge ;;
 esac
 convert \( "$frame" -resize 550x440 -background '#14202b' -gravity center -extent 550x440 \) \( "$view.png" -resize 550x440 -background '#14202b' -gravity center -extent 550x440 \) +append "$view-row.png"
done
convert w.miff edge-row.png sweep-row.png low-row.png -append -quality 96 Batmobile-V43-wings.jpg
