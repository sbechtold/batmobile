set -eu
cd build/m84
panel(){
 montage "$@" -font DejaVu-Sans-Bold -pointsize 24 -fill white -background '#202329' -tile 2x -geometry 950x570+6+12 "$file.jpg"
}
for v in V83 V84;do
 convert "Batmobile-$v-profile.png" -stroke "#ffe485" -strokewidth 3 -fill none -draw "$(cat "$v.mvg")" "$v-trace.png"
done
file=Batmobile-V84-arcs
panel -label "V83    /    Sampled ridges" V83-trace.png -label "V84    /    Sampled ridges" V84-trace.png -label "V83    /    Surface" Batmobile-V83-profile.png -label "V84    /    Surface" Batmobile-V84-profile.png
file=Batmobile-V84-views
panel -label 'V83   /   Outer face' Batmobile-V83-detail.png -label 'V84   /   Outer face' Batmobile-V84-detail.png -label 'V83   /   Side profile' Batmobile-V83-profile.png -label 'V84   /   Side profile' Batmobile-V84-profile.png -label 'V83   /   Rear' Batmobile-V83-stern.png -label 'V84   /   Rear' Batmobile-V84-stern.png
file=Batmobile-V84-points
panel -label 'V84   /   Lower spine from below' Batmobile-V84-lower.png -label 'V84   /   Overhead' Batmobile-V84-plan.png -label 'V84   /   Rear quarter' Batmobile-V84-sweep.png -label 'V84   /   Straight rear' Batmobile-V84-rear.png
convert Batmobile-V84-detail.png -quality 94 Batmobile-V84-detail.jpg
[ -n "${REFS:-}" ] || exit 0
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
convert "$REFS/image(20261221-112359).png" -crop 1200x730+0+340 +repage "$d/rear.png"
convert "$REFS/image(20261221-112414).png" -crop 1040x560+0+170 +repage "$d/quarter.png"
convert "$REFS/image(20261221-112414).png" -crop 715x440+62+203 +repage "$d/side.png"
file=Batmobile-V84-reference
panel -label 'Bare shell   /   Inside' "$d/rear.png" -label 'V84   /   Inside' Batmobile-V84-stern.png -label 'Bare shell   /   Outside' "$d/side.png" -label 'V84   /   Outside' Batmobile-V84-detail.png -label 'Bare shell   /   Rear quarter' "$d/quarter.png" -label 'V84   /   Rear quarter' Batmobile-V84-sweep.png
