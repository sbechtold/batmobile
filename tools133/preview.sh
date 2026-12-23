set -e
blender -b -t 8 -P tools133/render.py -- 132 133
for v in 132 133; do
 convert out/stripquarter$v.png out/stripside$v.png out/stripflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/stripcol$v.png
done
convert out/stripcol132.png out/stripcol133.png +append out/V133-quarter.png
