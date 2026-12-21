set -eu
cd build/m72
label(){
 convert Batmobile-V"$1"-"$2".png -background '#15212d' -gravity North -splice 0x68 -gravity NorthWest -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +30+15 "$3" "$2$1.png"
}
for n in 71 72;do
 label "$n" side "V$n   /   Side elevation"
 label "$n" grazing "V$n   /   Wheel arch"
done
convert side71.png side72.png -append -quality 97 Batmobile-V72-profile.jpg
convert grazing71.png grazing72.png -append -quality 97 Batmobile-V72-arch.jpg
label 72 left "Left rear"
label 72 right "Right rear"
label 72 raised "Elevated rear"
label 72 rear "Straight rear"
label 72 inside "Inside face"
label 72 outside "Outside face"
label 72 front "Looking back from the cockpit"
label 72 high "High three-quarter"
montage left72.png right72.png raised72.png rear72.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V72-rear.jpg
montage inside72.png outside72.png front72.png high72.png -tile 2x2 -geometry +3+3 -background '#15212d' -quality 97 Batmobile-V72-angles.jpg
for n in top whole;do convert Batmobile-V72-$n.png -quality 97 Batmobile-V72-$n.jpg; done
