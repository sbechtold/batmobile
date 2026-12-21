set -eu
source=$(realpath "$1")
rear=$(realpath build/m50/ref.miff)
old=$(realpath build/m58)
cd build/m59
banner(){
 convert -size 1400x66 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 30 -gravity center "caption:$1" "$2"
}
banner 'Source photograph' src.miff
banner 'V58    /    Previous profile' a.miff
banner 'V59    /    Swept shark fin' b.miff
convert "$source" -crop 954x470+954+585 +repage -resize 1400x690! side.miff
convert src.miff side.miff a.miff "$old"/newside.png b.miff newside.png -append -quality 96 Batmobile-V59-side.jpg
convert src.miff "$rear" a.miff "$old"/newrear.png b.miff newrear.png -gravity center -background '#626262' -append -quality 96 Batmobile-V59-rear.jpg
convert \( a.miff "$old"/newangle.png "$old"/newtop.png -append \) \( b.miff newangle.png newtop.png -append \) +append -resize 2150x -quality 96 Batmobile-V59-sweep.jpg
