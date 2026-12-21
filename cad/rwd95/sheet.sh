set -eu
cd build/m95
panel(){
 convert -size 1800x80 xc:'#202938' -font DejaVu-Sans -pointsize 34 -fill white -gravity West -annotate +42+0 "$2" "$1.png" -append "$1.miff"
}
panel assembled "V95    /    Rear drive     •     V91 exterior"
panel chassis "Front switch     /     Battery     /     Motor     /     Rear drive"
panel side "139 mm wheelbase     •     26 mm front     /     30.25 mm rear"
panel lift "Shell lifted 65 mm     /     Four mounting points"
panel bottom "Underside     /     Recessed switch opening and flush chassis"
panel drive "Rear axle at left     /     18T bi-cone and revised 10T bevel     /     Pinion envelope"
convert assembled.miff chassis.miff side.miff -append -quality 94 Batmobile-V95-assembly.jpg
convert lift.miff bottom.miff drive.miff -append -quality 94 Batmobile-V95-details.jpg
