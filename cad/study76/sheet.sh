set -eu
cd build/m76
for n in tips back quarter side inside top front; do
 convert Batmobile-V76-$n.png -quality 97 Batmobile-V76-$n.jpg
done
montage Batmobile-V76-side.png Batmobile-V76-inside.png Batmobile-V76-front.png Batmobile-V76-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V76-views.jpg
convert ../m75/Batmobile-V75-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V75   /   Broad ends' old.png
convert Batmobile-V76-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V76   /   Pointed ends' new.png
convert old.png new.png -append -quality 97 Batmobile-V76-comparison.jpg
for n in 75 76; do
 convert Batmobile-V$n-tips.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Looking down the trailing edge" tips$n.png
done
convert tips75.png tips76.png -append -quality 97 Batmobile-V76-trailing.jpg
