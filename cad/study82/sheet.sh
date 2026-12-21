set -eu
cd build/m82
panel(){
 montage "$@" -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 950x570+6+12 "$file.jpg"
}
file=Batmobile-V82-views
panel -label 'V81   /   Rear' Batmobile-V81-stern.png -label 'V82   /   Rear' Batmobile-V82-stern.png -label 'V81   /   Rear quarter' Batmobile-V81-sweep.png -label 'V82   /   Rear quarter' Batmobile-V82-sweep.png -label 'V82   /   Profile' Batmobile-V82-profile.png -label 'V82   /   Overhead' Batmobile-V82-plan.png
convert Batmobile-V82-detail.png -quality 94 Batmobile-V82-detail.jpg
[ -n "${REFS:-}" ] || exit 0
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
convert "$REFS/image(20261221-112359).png" -crop 1200x730+0+340 +repage "$d/rear.png"
convert "$REFS/image(20261221-112414).png" -crop 1040x560+0+170 +repage "$d/quarter.png"
convert "$REFS/image(20261221-112414).png" -crop 715x440+62+203 +repage "$d/side.png"
file=Batmobile-V82-reference
panel -label 'Bare shell   /   Inside' "$d/rear.png" -label 'V82   /   Inside' Batmobile-V82-stern.png -label 'Bare shell   /   Outside' "$d/side.png" -label 'V82   /   Outside' Batmobile-V82-detail.png -label 'Bare shell   /   Rear quarter' "$d/quarter.png" -label 'V82   /   Rear quarter' Batmobile-V82-sweep.png
