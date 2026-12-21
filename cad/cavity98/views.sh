set -eu
cd build/m98
label(){
 convert -size 2200x134 xc:'#192332' -font DejaVu-Sans-Bold -pointsize 54 -gravity West -fill "$2" -annotate +64+0 "$3" "$1.png" -append "$1-label.png"
}
label before '#ffcf90' 'V97    /    Original underside                                      Nose  →'
label after '#77e6cf' 'V98    /    Sloped hood cavity                                   Nose  →'
label beforehood '#ffcf90' 'V97    /    Pocket behind the turbine'
label afterhood '#77e6cf' 'V98    /    Sloped sides and a flat center'
label straps '#77e6cf' 'V98    /    Two identical motor straps'
label deck '#ffffff' 'V98    /    Rear drive and 5 mm ride height'
label assembled '#ffffff' 'V98    /    V91 exterior'
convert before-label.png after-label.png -append -resize 1800 -quality 94 Batmobile-V98-underside.jpg
convert beforehood-label.png -size 18x1694 xc:'#192332' afterhood-label.png +append -resize 2400 -quality 94 Batmobile-V98-hood.jpg
convert assembled-label.png deck-label.png straps-label.png -append -resize 1600 -quality 94 Batmobile-V98-assembly.jpg
