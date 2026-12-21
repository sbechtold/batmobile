set -eu
cd build/m68
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x76 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +32+17 "$3" "$2$1.png"
}
for n in 67 68;do
 label "$n" profile "V$n   /   Inner fin root"
 label "$n" deck "V$n   /   Rear deck"
done
label 68 left "Rear quarter   /   A"
label 68 right "Rear quarter   /   B"
label 68 raised "Elevated rear"
label 68 low "Low rear"
montage profile67.png profile68.png deck67.png deck68.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V68-joins.jpg
montage left68.png right68.png raised68.png low68.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V68-angles.jpg
for n in rear top whole;do convert Batmobile-V68-$n.png -quality 97 Batmobile-V68-$n.jpg; done
mv Batmobile-V68-whole.jpg Batmobile-V68-perspective.jpg
