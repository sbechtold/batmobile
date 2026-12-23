set -e
blender -b -t 12 --python-exit-code 1 -P tools143/render.py -- 142 143
for v in 142 143; do
 convert out/sillquarter$v.png out/sillcorner$v.png out/sillside$v.png out/sillflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/sillcol$v.png
done
convert out/sillcol142.png out/sillcol143.png +append out/V143-quarter.png
convert out/sillquarter143.png out/sillopposite143.png -append out/V143-both-sides.png
