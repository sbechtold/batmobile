set -eu
cd build/m73
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x68 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +30+15 "$3" "$2$1.png"
}
for n in 72 73;do
 label "$n" side "V$n   /   Side elevation"
 label "$n" grazing "V$n   /   Wheel arch"
done
convert side72.png side73.png -append -quality 97 Batmobile-V73-profile.jpg
convert grazing72.png grazing73.png -append -quality 97 Batmobile-V73-arch.jpg
label 73 left "Left rear"
label 73 right "Right rear"
label 73 raised "Elevated rear"
label 73 rear "Straight rear"
label 73 inside "Inside face"
label 73 outside "Outside face"
label 73 front "Looking back from the cockpit"
label 73 high "High three-quarter"
montage left73.png right73.png raised73.png rear73.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V73-rear.jpg
montage inside73.png outside73.png front73.png high73.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V73-angles.jpg
for n in top whole;do convert Batmobile-V73-$n.png -quality 97 Batmobile-V73-$n.jpg; done
label 72 reference "V72   /   Outer fender"
label 73 reference "V73   /   Outer fender"
convert reference72.png reference73.png -append -quality 97 Batmobile-V73-reference.jpg
convert Batmobile-V73-car.png -quality 97 Batmobile-V73-car.jpg
