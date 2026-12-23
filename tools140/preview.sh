set -e
blender -b -t 12 --python-exit-code 1 -P tools140/render.py -- 139 140
for v in 139 140; do
 convert out/creasequarter$v.png out/creasecorner$v.png out/creaseside$v.png out/creaseflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/creasecol$v.png
done
convert out/creasecol139.png out/creasecol140.png +append out/V140-quarter.png
convert out/creasequarter140.png out/creaseopposite140.png -append out/V140-both-sides.png
