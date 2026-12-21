#!/bin/sh
set -eu
cd build/m32
banner(){
 convert -background '#20252b' -fill white -font DejaVu-Sans-Bold -pointsize 27 -size 1720x71 -gravity center "caption:$1" miff:-
}
banner 'V31    /    Previous shell' >a.miff
banner 'V32    /    Revised hood, canopy and fenders     •     Same wheelbase and tires' >b.miff
banner 'V32    /    Assembly views' >c.miff
convert -background '#20252b' -gravity center a.miff ../m31/side.png b.miff side.png c.miff quarter.png top.png back.png -resize '1720x>' -append -quality 90 Batmobile-V32-preview.jpg
cp Batmobile-V32-preview.jpg ../../evidence/
