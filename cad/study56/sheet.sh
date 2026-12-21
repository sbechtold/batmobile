set -eu
old=$(realpath build/m55)
photo=$(realpath build/m50/ref.miff)
cd build/m56
banner(){
 convert -size 1400x68 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner 'V55    /    Previous fins' a.miff
banner 'V56    /    Arched ribs' b.miff
banner 'Source photograph' c.miff
convert c.miff "$photo" a.miff "$old"/newrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 95 Batmobile-V56-rear.jpg
convert \( a.miff \( "$old"/newangle.png -resize 1331x -background "#626262" -gravity center -extent 1400x850 \) "$old"/newside.png "$old"/newtop.png -append \) \( b.miff newangle.png newside.png newtop.png -append \) +append -resize 2150x -quality 95 Batmobile-V56-corners.jpg
for n in c a b; do convert "$n.miff" -resize 560x -gravity center -background '#16212c' -extent 560x46 "$n-title.miff"; done
convert \( c-title.miff \( "$photo" -crop 510x460+0+0 +repage -resize 560x \) -append \) \( a-title.miff \( "$old"/newrear.png -crop 510x460+0+0 +repage -resize 560x \) -append \) \( b-title.miff \( newrear.png -crop 510x460+0+0 +repage -resize 560x \) -append \) +append -quality 97 Batmobile-V56-fins.jpg
