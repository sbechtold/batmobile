set -eu
cd build/m83
panel(){
 montage "$@" -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 950x570+6+12 "$file.jpg"
}
file=Batmobile-V83-views
panel -label 'V82   /   Outer face' Batmobile-V82-detail.png -label 'V83   /   Outer face' Batmobile-V83-detail.png -label 'V82   /   Side profile' Batmobile-V82-profile.png -label 'V83   /   Side profile' Batmobile-V83-profile.png -label 'V82   /   Rear' Batmobile-V82-stern.png -label 'V83   /   Rear' Batmobile-V83-stern.png
file=Batmobile-V83-points
panel -label 'V83   /   Lower spine from below' Batmobile-V83-lower.png -label 'V83   /   Overhead' Batmobile-V83-plan.png -label 'V83   /   Rear quarter' Batmobile-V83-sweep.png -label 'V83   /   Straight rear' Batmobile-V83-rear.png
convert Batmobile-V83-detail.png -quality 94 Batmobile-V83-detail.jpg
[ -n "${REFS:-}" ] || exit 0
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
convert "$REFS/image(20261221-112359).png" -crop 1200x730+0+340 +repage "$d/rear.png"
convert "$REFS/image(20261221-112414).png" -crop 1040x560+0+170 +repage "$d/quarter.png"
convert "$REFS/image(20261221-112414).png" -crop 715x440+62+203 +repage "$d/side.png"
file=Batmobile-V83-reference
panel -label 'Bare shell   /   Inside' "$d/rear.png" -label 'V83   /   Inside' Batmobile-V83-stern.png -label 'Bare shell   /   Outside' "$d/side.png" -label 'V83   /   Outside' Batmobile-V83-detail.png -label 'Bare shell   /   Rear quarter' "$d/quarter.png" -label 'V83   /   Rear quarter' Batmobile-V83-sweep.png
