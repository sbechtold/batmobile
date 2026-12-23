set -e
blender -b -t 12 --python-exit-code 1 -P tools145/render.py -- 144 145
for v in 144 145; do
 convert out/podquarter$v.png out/podcorner$v.png out/podside$v.png out/podflare$v.png out/podedge$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/podcol$v.png
done
convert out/podcol144.png out/podcol145.png +append out/V145-quarter.png
convert out/podquarter145.png out/podopposite145.png -append out/V145-both-sides.png
