set -eu
cd build/m80
for n in plan detail reference tips back quarter side inside top front; do
 convert Batmobile-V80-$n.png -quality 97 Batmobile-V80-$n.jpg
done
montage Batmobile-V80-side.png Batmobile-V80-inside.png Batmobile-V80-front.png Batmobile-V80-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V80-views.jpg
convert Batmobile-V79-previous.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Previous' old.png
convert Batmobile-V80-back.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V80   /   Tapered fins' new.png
convert old.png new.png -append -quality 97 Batmobile-V80-comparison.jpg
for n in 79 80; do
 convert Batmobile-V$n-tips.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Looking down the trailing edge" tips$n.png
done
convert tips79.png tips80.png -append -quality 97 Batmobile-V80-trailing.jpg
convert Batmobile-V79-oldside.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Previous' before.png
convert Batmobile-V80-side.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V80   /   Tapered fins' after.png
convert before.png after.png -append -quality 97 Batmobile-V80-profile.jpg
convert Batmobile-V79-olddetail.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V79   /   Previous' before.png
convert Batmobile-V80-detail.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 'V80   /   Tapered fins' after.png
convert before.png after.png -append -quality 97 Batmobile-V80-join.jpg
for n in 79 80; do
 convert Batmobile-V$n-plan.png -background '#15212d' -gravity North -splice 0x62 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +24+11 "V$n   /   Direct overhead" plan$n.png
done
convert plan79.png plan80.png -append -quality 97 Batmobile-V80-taper.jpg
