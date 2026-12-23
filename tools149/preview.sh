set -e
blender -b -t 10 --python-exit-code 1 -P tools149/render.py -- 149 148
for v in 148 149; do
 convert out/sillsill$v.png out/silllow$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/sillcol$v.png
done
convert out/sillcol148.png out/sillcol149.png +append out/V149-comparison.png
convert out/sillother149.png out/silllow149.png -append out/V149-vents.png
