set -eu
cd build/m74
for n in back quarter side inside top front; do
 convert Batmobile-V74-$n.png -quality 97 Batmobile-V74-$n.jpg
done
montage Batmobile-V74-side.png Batmobile-V74-inside.png Batmobile-V74-front.png Batmobile-V74-quarter.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 96 Batmobile-V74-views.jpg
