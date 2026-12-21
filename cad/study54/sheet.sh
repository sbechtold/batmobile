set -eu
old=$(realpath build/m53)
photo=$(realpath build/m50/ref.miff)
cd build/m54
banner(){
 convert -size 1400x68 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner 'V53    /    Previous fins' a.miff
banner 'V54    /    Broader arches' b.miff
banner 'Source photograph' c.miff
convert c.miff "$photo" a.miff "$old"/newrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 95 Batmobile-V54-rear.jpg
convert \( a.miff "$old"/newangle.png "$old"/newside.png "$old"/newtop.png -append \) \( b.miff newangle.png newside.png newtop.png -append \) +append -resize 2150x -quality 95 Batmobile-V54-corners.jpg
for n in c a b; do convert "$n.miff" -resize 560x -gravity center -background '#16212c' -extent 560x46 "$n-title.miff"; done
convert \( c-title.miff \( "$photo" -crop 510x460+0+0 +repage -resize 560x \) -append \) \( a-title.miff \( "$old"/newrear.png -crop 510x460+0+0 +repage -resize 560x \) -append \) \( b-title.miff \( newrear.png -crop 510x460+0+0 +repage -resize 560x \) -append \) +append -quality 97 Batmobile-V54-fins.jpg
