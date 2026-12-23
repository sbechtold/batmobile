set -e
blender -b -t 8 -P tools131/render.py -- 130 131
for v in 130 131; do
 convert out/quarter$v.png out/side$v.png out/flare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/col$v.png
done
convert out/col130.png out/col131.png +append out/V131-quarter.png
