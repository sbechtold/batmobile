set -eu
out=build/m81
panel() {
 montage "$@" -font DejaVu-Sans-Bold -pointsize 23 -fill white -background '#202329' -tile 2x -geometry 900x545+6+12 "$out/$file.jpg"
}
file=Batmobile-V81-fins
panel -label 'V80    /    Rear' "$out/Batmobile-V80-stern.png" -label 'V81    /    Rear' "$out/Batmobile-V81-stern.png" -label 'V81    /    Outer face' "$out/Batmobile-V81-profile.png" -label 'V81    /    Straight back' "$out/Batmobile-V81-rear.png" -label 'V81    /    Overhead' "$out/Batmobile-V81-plan.png" -label 'V81    /    Rear quarter' "$out/Batmobile-V81-sweep.png"
[ -n "${REFS:-}" ] || exit 0
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
pair(){
 convert "$REFS/image(20261221-$1).png" -crop "$2" +repage "$d/$3.png"
}
pair 112337 1120x950+10+275 nose
pair 112359 1200x810+0+287 stern
pair 112408 1536x990+0+100 cabin
pair 112414 1536x810+0+120 sweep
pair 112431 1472x720+0+185 side
file=Batmobile-V81-rear
panel -label 'Bare shell    /    Rear' "$d/stern.png" -label 'V81    /    Rear' "$out/Batmobile-V81-stern.png" -label 'Bare shell    /    Rear quarter' "$d/sweep.png" -label 'V81    /    Rear quarter' "$out/Batmobile-V81-sweep.png"
file=Batmobile-V81-body
panel -label 'Bare shell    /    Nose' "$d/nose.png" -label 'V81    /    Nose' "$out/Batmobile-V81-nose.png" -label 'Bare shell    /    Cockpit' "$d/cabin.png" -label 'V81    /    Cockpit' "$out/Batmobile-V81-cabin.png" -label 'Bare shell    /    Front quarter' "$d/side.png" -label 'V81    /    Front quarter' "$out/Batmobile-V81-side.png"
