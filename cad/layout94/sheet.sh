set -eu
cd build/m94
label(){
 convert -size 1800x104 xc:'#202838' -font DejaVu-Sans-Bold -pointsize 35 -fill white -gravity West -annotate +50+0 "$2" "$1.miff"
}
label a 'Current   /   Front drive                                      Nose at left'
label b 'Proposed   /   Rear drive                                   Nose at left'
label c 'Switch (purple)    •    Battery (black)    •    Motor (orange)    •    Gears (green)'
convert a.miff front.png b.miff rear.png c.miff -append -quality 96 Batmobile-V94-layout.jpg
