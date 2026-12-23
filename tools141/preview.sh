set -e
blender -b -t 12 --python-exit-code 1 -P tools141/render.py -- 140 141
for v in 140 141; do
 convert out/fairquarter$v.png out/faircorner$v.png out/fairside$v.png out/fairflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/faircol$v.png
done
convert out/faircol140.png out/faircol141.png +append out/V141-quarter.png
convert out/fairquarter141.png out/fairopposite141.png -append out/V141-both-sides.png
