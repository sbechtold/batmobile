set -eu
cd build/m67
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x76 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+17 "$3" "$2$1.png"
}
for n in 66 67;do
 label "$n" profile "V$n   /   Trailing edge"
 label "$n" deck "V$n   /   Rear deck"
done
label 67 left "Rear quarter   /   A"
label 67 right "Rear quarter   /   B"
label 67 raised "Elevated rear"
label 67 low "Low rear"
montage profile66.png profile67.png deck66.png deck67.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V67-joins.jpg
montage left67.png right67.png raised67.png low67.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V67-angles.jpg
for n in rear top whole;do convert Batmobile-V67-$n.png -quality 97 Batmobile-V67-$n.jpg; done
mv Batmobile-V67-whole.jpg Batmobile-V67-perspective.jpg
