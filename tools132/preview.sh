set -e
blender -b -t 8 -P tools132/render.py -- 131 132
for v in 131 132; do
 convert out/quarter$v.png out/side$v.png out/flare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/col$v.png
done
convert out/col131.png out/col132.png +append out/V132-quarter.png
