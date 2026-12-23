set -e
blender -b -t 8 -P tools136/render.py -- 135 136
for v in 135 136; do
 convert out/pointquarter$v.png out/pointside$v.png out/pointflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/pointcol$v.png
done
convert out/pointcol135.png out/pointcol136.png +append out/V136-quarter.png
convert out/pointside136.png out/pointopposite136.png -append out/V136-both-sides.png
