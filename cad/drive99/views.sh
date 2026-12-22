set -eu
cd build/m99
for n in v98 v99;do
 if [ "$n" = v98 ];then label='V98    /    10 teeth     •     1.45 mm axial span'; else label='V99    /    7 teeth     •     2.65 mm axial span';fi
 convert -size 1500x125 xc:'#18232f' -font DejaVu-Sans-Bold -fill white -pointsize 49 -gravity West -annotate +44+0 "$label" "$n.png" -append "$n-panel.png"
done
convert v98-panel.png -size 12x1105 xc:'#18232f' v99-panel.png +append -resize 1800 -quality 95 V99-bevels.jpg
convert mounted.png -quality 95 V99-installed.jpg
