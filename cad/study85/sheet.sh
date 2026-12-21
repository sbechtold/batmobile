set -eu
cd build/m85
panel(){
 montage "$@" -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 950x570+6+12 "$file.jpg"
}
for v in V84 V85;do
 convert "Batmobile-$v-profile.png" -stroke "#ffe485" -strokewidth 3 -fill none -draw "$(cat "$v.mvg")" "$v-trace.png"
done
file=Batmobile-V85-arcs
panel -label "V84    /    Sampled ridges" V84-trace.png -label "V85    /    Sampled ridges" V85-trace.png -label "V84    /    Surface" Batmobile-V84-profile.png -label "V85    /    Surface" Batmobile-V85-profile.png
file=Batmobile-V85-views
panel -label 'V84   /   Outer face' Batmobile-V84-detail.png -label 'V85   /   Outer face' Batmobile-V85-detail.png -label 'V84   /   Lower spine from below' Batmobile-V84-lower.png -label 'V85   /   Lower spine from below' Batmobile-V85-lower.png -label 'V84   /   Rear' Batmobile-V84-stern.png -label 'V85   /   Rear' Batmobile-V85-stern.png
file=Batmobile-V85-points
panel -label 'V85   /   Lower spine from below' Batmobile-V85-lower.png -label 'V85   /   Overhead' Batmobile-V85-plan.png -label 'V85   /   Rear quarter' Batmobile-V85-sweep.png -label 'V85   /   Straight rear' Batmobile-V85-rear.png
convert Batmobile-V85-detail.png -quality 94 Batmobile-V85-detail.jpg
[ -n "${REFS:-}" ] || exit 0
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
convert "$REFS/image(20261221-112359).png" -crop 1200x730+0+340 +repage "$d/rear.png"
convert "$REFS/image(20261221-112414).png" -crop 1040x560+0+170 +repage "$d/quarter.png"
convert "$REFS/image(20261221-112414).png" -crop 715x440+62+203 +repage "$d/side.png"
file=Batmobile-V85-reference
panel -label 'Bare shell   /   Inside' "$d/rear.png" -label 'V85   /   Inside' Batmobile-V85-stern.png -label 'Bare shell   /   Outside' "$d/side.png" -label 'V85   /   Outside' Batmobile-V85-detail.png -label 'Bare shell   /   Rear quarter' "$d/quarter.png" -label 'V85   /   Rear quarter' Batmobile-V85-sweep.png
