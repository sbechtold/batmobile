set -eu
old=$(realpath build/m52)
photo=$(realpath build/m50/ref.miff)
cd build/m53
banner(){
 convert -size 1400x68 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner 'V52    /    Previous shoulders' a.miff
banner 'V53    /    Covered tires and swept ribs' b.miff
banner 'Source photograph' c.miff
convert c.miff "$photo" a.miff "$old"/newrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 95 Batmobile-V53-rear.jpg
convert \( a.miff "$old"/newangle.png "$old"/newside.png "$old"/newtop.png -append \) \( b.miff newangle.png newside.png newtop.png -append \) +append -resize 2150x -quality 95 Batmobile-V53-corners.jpg
