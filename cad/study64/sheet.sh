set -eu
cd build/m64
for n in 63 64; do
 for view in wing start; do
 convert Batmobile-V$n-$view.png -background '#15212d' -gravity North -splice 0x72 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+16 "V$n" $view$n.png
 done
done
convert wing63.png wing64.png -append -quality 97 Batmobile-V64-comparison.jpg
convert start63.png start64.png -append -quality 97 Batmobile-V64-closeup.jpg
convert Batmobile-V64-car.png -quality 97 Batmobile-V64-perspective.jpg
