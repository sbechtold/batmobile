set -e
blender -b -t 12 --python-exit-code 1 -P tools146/render.py -- 145 146
for v in 145 146; do
 convert out/linevent$v.png out/linedetail$v.png out/lineside$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/linecol$v.png
done
convert out/linecol145.png out/linecol146.png +append out/V146-quarter.png
convert out/linevent146.png out/lineother146.png -append out/V146-both-sides.png
