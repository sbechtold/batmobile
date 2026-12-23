set -e
blender -b -t 8 -P tools135/render.py -- 134 135
for v in 134 135; do
 convert out/bendquarter$v.png out/bendside$v.png out/bendflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/bendcol$v.png
done
convert out/bendcol134.png out/bendcol135.png +append out/V135-quarter.png
convert out/bendside135.png out/bendopposite135.png -append out/V135-both-sides.png
