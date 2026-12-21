set -eu
cd build/m63
for n in 62 63; do
 convert Batmobile-V$n-wing.png -background '#15212d' -gravity North -splice 0x80 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +35+18 "V$n   /   Rear shoulder" wing$n.png
done
convert wing62.png wing63.png -append -quality 97 Batmobile-V63-comparison.jpg
convert Batmobile-V63-car.png -quality 97 Batmobile-V63-perspective.jpg
convert root.png newangle.png newside.png -gravity center -background '#333333' -append -quality 97 Batmobile-V63-details.jpg
convert newrear.png top.png -append -quality 97 Batmobile-V63-symmetry.jpg
