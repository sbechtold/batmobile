set -eu
cd build/full86
montage Batmobile-V86-{front,rear}.png -background '#202329' -tile 1x -geometry 1780x975+0+6 -quality 95 Batmobile-V86-car.jpg
montage Batmobile-V86-{nose,tail}.png -background '#202329' -tile 2x -geometry 1045x590+3+0 ends.png
montage Batmobile-V86-side.png Batmobile-V86-plan.png ends.png -background '#202329' -tile 1x -geometry +0+6 -quality 95 Batmobile-V86-profiles.jpg
