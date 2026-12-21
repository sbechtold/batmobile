set -eu
cd build/m91
panel(){
 montage -label "V90    /    $2" Batmobile-V90-$1.png -label "V91    /    $2" Batmobile-V91-$1.png -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 960x740+6+9 "$1.miff"
}
panel reararch 'Rear fender'
panel frontarch 'Front insets'
panel glass 'Cockpit'
convert reararch.miff frontarch.miff glass.miff -append -quality 95 Batmobile-V91-details.jpg
montage Batmobile-V91-front.png Batmobile-V91-rear.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V91-car.jpg
