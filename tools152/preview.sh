set -e
blender -b -t 10 --python-exit-code 1 -P tools152/render.py -- 152 151
for v in 151 152; do
 convert out/lineside$v.png out/linearch$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/linecol$v.png
done
convert out/linecol151.png out/linecol152.png +append out/V152-comparison.png
convert out/lineside152.png out/lineother152.png -append out/V152-both-sides.png
