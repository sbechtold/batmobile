set -eu
cd build/m102
for n in v99 v102;do
 if [ "$n" = v99 ];then label='V99    /    7 teeth     •     2.65 mm axial span'; else label='V102    /    7 teeth     •     3.25 mm axial span';fi
 convert -size 1500x125 xc:'#18232f' -font DejaVu-Sans-Bold -fill white -pointsize 49 -gravity West -annotate +44+0 "$label" "$n.png" -append "$n-panel.png"
done
convert v99-panel.png -size 12x1105 xc:'#18232f' v102-panel.png +append -resize 1800 -quality 95 V102-bevels.jpg
convert mounted.png -quality 95 V102-installed.jpg
