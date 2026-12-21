set -eu
cd build/m75
for n in back quarter side inside top front; do
 convert Batmobile-V75-$n.png -quality 97 Batmobile-V75-$n.jpg
done
montage Batmobile-V75-side.png Batmobile-V75-inside.png Batmobile-V75-front.png Batmobile-V75-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V75-views.jpg
convert ../m74/Batmobile-V74-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V74   /   Separate ribs' old.png
convert Batmobile-V75-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V75   /   Continuous sweep' new.png
convert old.png new.png -append -quality 97 Batmobile-V75-comparison.jpg
