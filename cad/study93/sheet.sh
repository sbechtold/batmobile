set -eu
cd build/m93
for v in V91 V93; do
 title="V91    /    Original      •      55.4 mm high"
 if [ "$v" = V93 ]; then title="V93    /    Option C      •      65.4 mm high"; fi
 convert -size 1800x110 xc:'#202938' -font DejaVu-Sans-Bold -pointsize 48 -fill white -gravity West -annotate +60+0 "$title" "$v.miff"
 convert "$v.miff" "$v-profile.png" -append "$v-side.miff"
 convert "$v.miff" "$v-quarter.png"  "$v-hood.png" -append "$v-angles.miff"
done
convert -size 12x680 xc:'#202938' divider.miff
convert V91-side.miff divider.miff V93-side.miff +append -quality 96 Batmobile-V93-profiles.jpg
convert V91-angles.miff V93-angles.miff +append -quality 96 Batmobile-V93-angles.jpg
convert V91-side.miff V93-side.miff -append -quality 96 Batmobile-V93-stacked.jpg
