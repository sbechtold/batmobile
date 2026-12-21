set -eu
source=$(realpath "$1")
rear=$(realpath build/m50/ref.miff)
old=$(realpath build/m59)
cd build/m60
banner(){
 convert -size 1400x66 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 30 -gravity center "caption:$1" "$2"
}
banner 'Source photograph' src.miff
banner 'V59    /    Shark fin' a.miff
banner 'V60    /    Straight outward flare' b.miff
convert "$source" -crop 954x470+954+585 +repage -resize 1400x690! side.miff
convert src.miff side.miff a.miff "$old"/newside.png b.miff newside.png -append -quality 96 Batmobile-V60-side.jpg
convert src.miff "$rear" a.miff "$old"/newrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 96 Batmobile-V60-rear.jpg
convert \( a.miff "$old"/newangle.png "$old"/newtop.png -append \) \( b.miff newangle.png newtop.png -append \) +append -resize 2150x -quality 96 Batmobile-V60-sweep.jpg
