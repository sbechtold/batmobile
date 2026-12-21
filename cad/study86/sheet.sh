set -eu
cd build/m86
panel(){
 montage "$@" -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 880x550+6+12 "$file.jpg"
}
file=Batmobile-V86-views
panel -label "V85    /    Rear wheel" Batmobile-V85-arch.png -label "V86    /    Rear wheel" Batmobile-V86-arch.png -label "V85    /    Outer shell" Batmobile-V85-bare.png -label "V86    /    Outer shell" Batmobile-V86-bare.png -label "V85    /    Shoulder" Batmobile-V85-shoulder.png -label "V86    /    Shoulder" Batmobile-V86-shoulder.png
montage -label "V85" Batmobile-V85-body.png -label "V86" Batmobile-V86-body.png -font DejaVu-Sans-Bold -pointsize 30 -fill white -background '#202329' -tile 1x -geometry 1850x600+6+12 Batmobile-V86-body.jpg
if [ -n "${REFS:-}" ];then
 convert "$REFS/image(20261221-112414).png" -crop 480x300+490+365 +repage rear.png
 convert "$REFS/image(20261221-112431).png" -crop 320x200+0+371 +repage front.png
 file=Batmobile-V86-reference
 panel -label "Frame photo    /    From behind" rear.png -label "V86    /    From behind" Batmobile-V86-rear.png -label "Frame photo    /    From ahead" front.png -label "V86    /    From ahead" Batmobile-V86-front.png
fi
