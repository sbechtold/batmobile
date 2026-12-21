set -eu
old=$(realpath build/m49)
photo=$(realpath "$1")
cd build/m50
label(){
 convert -size 1400x64 -background '#17202a' -fill white -font DejaVu-Sans-Bold -pointsize 29 -gravity center "caption:$1" "$2"
}
label 'REAR    /    Reference photo' source.miff
label 'V50    /    Blender geometry' now.miff
label 'V49    /    Previous geometry' then.miff
convert "$photo" -crop 1460x814+230+255 +repage -resize 1400x780 ref.miff
convert source.miff ref.miff now.miff stern.png -append -quality 96 Batmobile-V50-reference.jpg
convert \( then.miff \( "$old"/stern.png -gravity center -background "#636363" -extent 1400x780 \) "$old"/quarter.png "$old"/profile.png -background '#636363' -gravity center -append \) \( now.miff stern.png quarter.png profile.png -append \) +append -resize 2100x -quality 96 Batmobile-V50-comparison.jpg
convert raking.png profile.png -gravity center -background "#636363" -append -quality 96 Batmobile-V50-fender.jpg
