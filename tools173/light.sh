set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -std=c++17 tools173/light.cpp -o "$d/light"
for v in 172 173;do
 for s in 1 -1;do
  "$d/light" out/V$v-shell.stl "$s" | convert pgm:- -resize 980 "$d/$v-$s.png"
 done
 convert "$d/$v-1.png" "$d/$v--1.png" -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" "$d/$v.png"
done
convert "$d/172.png" "$d/173.png" +append out/V173-surface.png
