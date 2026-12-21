set -eu
cd build/m70
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x68 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +30+15 "$3" "$2$1.png"
}
for n in 69 70;do
 label "$n" side "V$n   /   Side elevation"
 label "$n" grazing "V$n   /   Looking along the ridge"
done
convert side69.png side70.png -append -quality 97 Batmobile-V70-profile.jpg
convert grazing69.png grazing70.png -append -quality 97 Batmobile-V70-ridge.jpg
label 70 left "Left rear"
label 70 right "Right rear"
label 70 raised "Elevated rear"
label 70 rear "Straight rear"
label 70 inside "Inside face"
label 70 outside "Outside face"
label 70 front "Looking back from the cockpit"
label 70 high "High three-quarter"
montage left70.png right70.png raised70.png rear70.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V70-rear.jpg
montage inside70.png outside70.png front70.png high70.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V70-angles.jpg
for n in top whole;do convert Batmobile-V70-$n.png -quality 97 Batmobile-V70-$n.jpg; done
