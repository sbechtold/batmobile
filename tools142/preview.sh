set -e
blender -b -t 12 --python-exit-code 1 -P tools142/render.py -- 141 142
for v in 141 142; do
 convert out/rollquarter$v.png out/rollcorner$v.png out/rollside$v.png out/rollflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/rollcol$v.png
done
convert out/rollcol141.png out/rollcol142.png +append out/V142-quarter.png
convert out/rollquarter142.png out/rollopposite142.png -append out/V142-both-sides.png
