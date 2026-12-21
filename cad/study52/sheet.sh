set -eu
photo=$(realpath build/m50/ref.miff)
cd build/m52
banner(){
 convert -size 1400x68 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner 'V51    /    Previous shoulders' a.miff
banner 'V52    /    Rounded shoulders' b.miff
banner 'Source photograph' c.miff
convert c.miff "$photo" a.miff oldrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 95 Batmobile-V52-rear.jpg
convert \( a.miff oldangle.png oldside.png oldtop.png -append \) \( b.miff newangle.png newside.png newtop.png -append \) +append -resize 2150x -quality 95 Batmobile-V52-corners.jpg
