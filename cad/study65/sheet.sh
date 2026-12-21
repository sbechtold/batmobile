set -eu
cd build/m65
for n in 64 65; do
 for view in wing start; do
 convert Batmobile-V$n-$view.png -background '#15212d' -gravity North -splice 0x72 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+16 "V$n" $view$n.png
 done
done
convert wing64.png wing65.png -append -quality 97 Batmobile-V65-comparison.jpg
convert start64.png start65.png -append -quality 97 Batmobile-V65-closeup.jpg
convert Batmobile-V65-car.png -quality 97 Batmobile-V65-perspective.jpg
convert Batmobile-V65-top.png -quality 97 Batmobile-V65-overhead.jpg
