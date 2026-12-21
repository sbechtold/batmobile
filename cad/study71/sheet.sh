set -eu
cd build/m71
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x68 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +30+15 "$3" "$2$1.png"
}
for n in 70 71;do
 label "$n" side "V$n   /   Side elevation"
 label "$n" grazing "V$n   /   Trailing edge"
done
convert side70.png side71.png -append -quality 97 Batmobile-V71-profile.jpg
convert grazing70.png grazing71.png -append -quality 97 Batmobile-V71-edge.jpg
label 71 left "Left rear"
label 71 right "Right rear"
label 71 raised "Elevated rear"
label 71 rear "Straight rear"
label 71 inside "Inside face"
label 71 outside "Outside face"
label 71 front "Looking back from the cockpit"
label 71 high "High three-quarter"
montage left71.png right71.png raised71.png rear71.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V71-rear.jpg
montage inside71.png outside71.png front71.png high71.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V71-angles.jpg
for n in top whole;do convert Batmobile-V71-$n.png -quality 97 Batmobile-V71-$n.jpg; done
