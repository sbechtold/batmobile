set -e
blender -b -t 12 --python-exit-code 1 -P tools139/render.py -- 138 139
for v in 138 139; do
 convert out/skinquarter$v.png out/skincorner$v.png out/skinside$v.png out/skinflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/skincol$v.png
done
convert out/skincol138.png out/skincol139.png +append out/V139-quarter.png
convert out/skinquarter139.png out/skinopposite139.png -append out/V139-both-sides.png
