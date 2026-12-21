set -eu
photo=$(realpath "$1")
old=$(realpath build/m50)
cd build/m51
label(){
 convert -size "$1"x70 -background '#15202c' -fill white -font DejaVu-Sans-Bold -pointsize 31 -gravity center "caption:$2" "$3"
}
label 1090 "Overhead reference" src.miff
label 1090 "V50" old.miff
label 1090 "V51" new.miff
convert "$photo" -crop 489x540+0+0 +repage -gravity center -background white -extent 545x540 -resize 1090x1080 ref.miff
convert \( src.miff ref.miff -append \) \( old.miff before.png -append \) \( new.miff after.png -append \) +append -resize 2320x -quality 95 Batmobile-V51-plan.jpg
label 1400 "V50" old.miff
label 1400 "V51" new.miff
convert \( old.miff "$old"/raking.png "$old"/profile.png "$old"/quarter.png "$old"/stern.png -gravity center -background '#626262' -append \) \( new.miff raking.png profile.png quarter.png stern.png -append \) +append -resize 2200x -quality 96 Batmobile-V51-rear.jpg
