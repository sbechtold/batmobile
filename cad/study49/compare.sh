set -eu
old=$(realpath build/m48)
photo=$(realpath "$1")
cd build/m49
label(){
 convert -size 1400x64 -background '#17202a' -fill white -font DejaVu-Sans-Bold -pointsize 29 -gravity center "caption:$1" "$2"
}
label 'REAR    /    Reference photo' source.miff
label 'V49    /    Blender geometry' now.miff
label 'V48    /    Previous geometry' then.miff
convert "$photo" -crop 1460x814+230+255 +repage -resize 1400x780 ref.miff
convert source.miff ref.miff now.miff stern.png -append -quality 96 Batmobile-V49-reference.jpg
convert \( then.miff \( "$old"/stern.png -gravity center -background "#636363" -extent 1400x780 \) "$old"/quarter.png "$old"/profile.png -background '#636363' -gravity center -append \) \( now.miff stern.png quarter.png profile.png -append \) +append -resize 2100x -quality 96 Batmobile-V49-comparison.jpg
