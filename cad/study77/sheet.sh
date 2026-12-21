set -eu
cd build/m77
for n in reference tips back quarter side inside top front; do
 convert Batmobile-V77-$n.png -quality 97 Batmobile-V77-$n.jpg
done
montage Batmobile-V77-side.png Batmobile-V77-inside.png Batmobile-V77-front.png Batmobile-V77-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V77-views.jpg
convert Batmobile-V76-previous.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V76   /   Previous' old.png
convert Batmobile-V77-back.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V77   /   Outboard crests' new.png
convert old.png new.png -append -quality 97 Batmobile-V77-comparison.jpg
for n in 76 77; do
 convert Batmobile-V$n-tips.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Looking down the trailing edge" tips$n.png
done
convert tips76.png tips77.png -append -quality 97 Batmobile-V77-trailing.jpg
