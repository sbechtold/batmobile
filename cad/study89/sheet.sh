set -eu
cd build/m89
panel(){
 montage -label "V88    /    $2" Batmobile-V88-$1.png -label "V89    /    $2" Batmobile-V89-$1.png -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 960x700+6+9 "$1.miff"
}
panel hood 'Hood and cockpit'
panel nose 'Turbine'
panel side 'Pipework and vents'
panel tail 'Deck and lamps'
convert hood.miff nose.miff side.miff tail.miff -append -quality 95 Batmobile-V89-details.jpg
montage Batmobile-V89-front.png Batmobile-V89-rear.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V89-car.jpg
