#!/bin/sh
set -eu
cd build/m31
banner(){
 convert -background '#20252b' -fill white -font DejaVu-Sans-Bold -pointsize 27 -size 1720x71 -gravity center "caption:$1" miff:-
}
banner 'V31    /    Overhead silhouette     •     234.4 × 96.0 mm' >a.miff
banner 'Side elevation     /     139 mm wheelbase     •     26 and 30.25 mm tires' >b.miff
convert top.png -resize 1720x top-small.png
montage quarter.png back.png -tile 2x1 -geometry '856x420+2+3' -background '#20252b' pair.png
convert -background '#20252b' -gravity center a.miff top-small.png b.miff side.png pair.png -append -quality 92 Batmobile-V31-preview.jpg
cp Batmobile-V31-preview.jpg ../../evidence/
