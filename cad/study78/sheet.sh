set -eu
cd build/m78
for n in reference tips back quarter side inside top front; do
 convert Batmobile-V78-$n.png -quality 97 Batmobile-V78-$n.jpg
done
montage Batmobile-V78-side.png Batmobile-V78-inside.png Batmobile-V78-front.png Batmobile-V78-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V78-views.jpg
convert Batmobile-V77-previous.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V77   /   Previous' old.png
convert Batmobile-V78-back.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V78   /   Crown and spines' new.png
convert old.png new.png -append -quality 97 Batmobile-V78-comparison.jpg
for n in 77 78; do
 convert Batmobile-V$n-tips.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Looking down the trailing edge" tips$n.png
done
convert tips77.png tips78.png -append -quality 97 Batmobile-V78-trailing.jpg
convert Batmobile-V77-oldside.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V77   /   Previous' before.png
convert Batmobile-V78-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V78   /   Crown and spines' after.png
convert before.png after.png -append -quality 97 Batmobile-V78-profile.jpg
