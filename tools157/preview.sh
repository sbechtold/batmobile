set -e
blender -b -t 10 --python-exit-code 1 -P tools157/render.py -- "${@:-157}"
for v in 156 157; do
 convert out/rollouter$v.png out/rollinner$v.png out/rollside$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/rollcol$v.png
done
convert out/rollcol156.png out/rollcol157.png +append out/V157-comparison.png
convert out/rollinner157.png out/rollouter157.png out/rollside157.png -append out/V157-front.png
