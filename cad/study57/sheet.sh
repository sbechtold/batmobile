set -eu
old=$(realpath build/m55)
cd build/m57
banner(){
 convert -size 1400x68 -background '#16212c' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner 'V55    /    Original bare fin' a.miff
banner 'V57    /    Blended fin root' b.miff
convert \( a.miff "$old"/bare.png \( "$old"/block.png -resize 1331x -gravity center -background "#626262" -extent 1400x850 \) -append \) \( b.miff newrear.png newangle.png -append \) +append -resize 2240x -quality 96 Batmobile-V57-join.jpg
convert b.miff newangle.png newside.png newtop.png -append -quality 96 Batmobile-V57-profile.jpg
