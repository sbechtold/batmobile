set -eu
cd build/m90
panel(){
 montage -label "V89    /    $2" Batmobile-V89-$1.png -label "V90    /    $2" Batmobile-V90-$1.png -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 960x740+6+9 "$1.miff"
}
panel nose 'Turbine'
panel hood 'Hood slots'
panel deck 'Trunk louvers'
panel tail 'Rear hardware'
panel shoulder 'Rear fender'
convert nose.miff hood.miff deck.miff tail.miff shoulder.miff -append -quality 95 Batmobile-V90-details.jpg
montage Batmobile-V90-front.png Batmobile-V90-rear.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V90-car.jpg
