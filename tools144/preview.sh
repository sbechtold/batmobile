set -e
blender -b -t 12 --python-exit-code 1 -P tools144/render.py -- 143 144
for v in 143 144; do
 convert out/podquarter$v.png out/podcorner$v.png out/podside$v.png out/podflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/podcol$v.png
done
convert out/podcol143.png out/podcol144.png +append out/V144-quarter.png
convert out/podquarter144.png out/podopposite144.png -append out/V144-both-sides.png
