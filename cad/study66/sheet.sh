set -eu
cd build/m66
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x76 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+17 "$3" "$2$1.png"
}
for n in 65 66;do
 label "$n" lead "V$n   /   Shoulder into fin"
 label "$n" return "V$n   /   Trailing edge into fender"
done
label 66 left "Rear quarter   /   A"
label 66 right "Rear quarter   /   B"
label 66 raised "Elevated rear"
label 66 low "Low rear"
montage lead65.png lead66.png return65.png return66.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V66-joins.jpg
montage left66.png right66.png raised66.png low66.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V66-angles.jpg
for n in rear top whole;do convert Batmobile-V66-$n.png -quality 97 Batmobile-V66-$n.jpg; done
mv Batmobile-V66-whole.jpg Batmobile-V66-perspective.jpg
