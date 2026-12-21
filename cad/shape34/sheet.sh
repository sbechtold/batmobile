set -eu
root=$(pwd)
cd build/m34
banner(){
 convert -background '#171e27' -fill white -font DejaVu-Sans-Bold -pointsize 27 -size 1720x71 -gravity center "caption:$1" miff:-
}
banner '34    /    Side elevation      •      139 mm wheelbase' >a.miff
banner 'Plan view     /     26 mm front and 30.25 mm rear tires' >b.miff
banner 'Front and rear     /     Shell with the existing running gear' >c.miff
convert top.png -resize 1720x top-small.png
montage front.png rear.png -tile 2x1 -geometry '854x520+2+3' -background '#171e27' pair.png
convert -background '#171e27' -gravity center a.miff side.png b.miff top-small.png c.miff pair.png -append -quality 88 Batmobile-V34-preview.jpg
montage quarter.png back.png -tile 1x2 -geometry '1440x690+0+3' -background '#171e27' -quality 90 Batmobile-V34-angles.jpg
cp Batmobile-V34-*.jpg "$root/evidence/"
inkscape outlines.svg -o Batmobile-V34-outlines.png
