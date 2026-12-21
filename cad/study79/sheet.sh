set -eu
cd build/m79
for n in detail reference tips back quarter side inside top front; do
 convert Batmobile-V79-$n.png -quality 97 Batmobile-V79-$n.jpg
done
montage Batmobile-V79-side.png Batmobile-V79-inside.png Batmobile-V79-front.png Batmobile-V79-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V79-views.jpg
convert Batmobile-V78-previous.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V78   /   Previous' old.png
convert Batmobile-V79-back.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Blended roots' new.png
convert old.png new.png -append -quality 97 Batmobile-V79-comparison.jpg
for n in 78 79; do
 convert Batmobile-V$n-tips.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Looking down the trailing edge" tips$n.png
done
convert tips78.png tips79.png -append -quality 97 Batmobile-V79-trailing.jpg
convert Batmobile-V78-oldside.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V78   /   Previous' before.png
convert Batmobile-V79-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Blended roots' after.png
convert before.png after.png -append -quality 97 Batmobile-V79-profile.jpg
convert Batmobile-V78-olddetail.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V78   /   Previous' before.png
convert Batmobile-V79-detail.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Crown and roots' after.png
convert before.png after.png -append -quality 97 Batmobile-V79-join.jpg
