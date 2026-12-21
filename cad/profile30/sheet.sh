#!/bin/sh
set -eu
cd build/m30
montage quarter.png back.png -tile 2x1 -geometry '856x420+2+3' -background '#21262d' pair.png
banner(){
 convert -background '#21262d' -fill white -font DejaVu-Sans-Bold -pointsize 28 -size 1720x72 -gravity center "caption:    $1" miff:-
}
banner 'V29    /    Previous body and matching tires' >a.miff
banner 'V30    /    Revised profile     •     26 mm front     /     30.25 mm rear     /     Common 19.5 mm rim' >b.miff
convert -background '#21262d' -gravity center a.miff ../m29/side.png b.miff side.png pair.png -append -quality 91 Batmobile-V30-preview.jpg
cp Batmobile-V30-preview.jpg ../../evidence/
