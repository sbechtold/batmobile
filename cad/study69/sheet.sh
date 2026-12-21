set -eu
cd build/m69
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x76 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+17 "$3" "$2$1.png"
}
for n in 68 69;do
 label "$n" profile "V$n   /   Inner fin root"
 label "$n" deck "V$n   /   Rear deck"
done
label 69 left "Rear quarter   /   A"
label 69 right "Rear quarter   /   B"
label 69 raised "Elevated rear"
label 69 low "Low rear"
montage profile68.png profile69.png deck68.png deck69.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V69-joins.jpg
montage left69.png right69.png raised69.png low69.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V69-angles.jpg
for n in rear top whole;do convert Batmobile-V69-$n.png -quality 97 Batmobile-V69-$n.jpg; done
mv Batmobile-V69-whole.jpg Batmobile-V69-perspective.jpg
