set -e
blender -b -t 8 -P tools137/render.py -- 136 137
for v in 136 137; do
 convert out/sweepquarter$v.png out/sweepside$v.png out/sweepflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/sweepcol$v.png
done
convert out/sweepcol136.png out/sweepcol137.png +append out/V137-quarter.png
convert out/sweepquarter137.png out/sweepopposite137.png -append out/V137-both-sides.png
