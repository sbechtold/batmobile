set -eu
base=$(realpath "$1")
cd "$2"
label(){
 convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 26 -size 900x62 -gravity center "caption:$1" miff:-
}
label 'V43   /   Existing shell' >v.miff
label 'Uploaded OBJ   /   Wheelbase aligned' >r.miff
for n in high plan sweep; do
 original="$base/$n.png"
 if test "$n" = plan; then original=baseline.png; fi
 convert \( "$original" -resize 900x \) \( "$n.png" -resize 900x \) +append "$n-pair.png"
done
convert \( v.miff r.miff +append \) high-pair.png plan-pair.png sweep-pair.png -append -quality 94 Batmobile-OBJ-comparison.jpg
convert -background '#14202b' -fill white -font DejaVu-Sans-Bold -pointsize 27 -size 1720x60 -gravity center 'caption:V43   /   Existing shell' "$base/side.png" 'caption:Uploaded OBJ   /   Wheelbase aligned' side.png -append -quality 95 Batmobile-OBJ-side.jpg
