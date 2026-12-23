set -e
blender -b -t 10 --python-exit-code 1 -P tools150/render.py -- 150 149
for v in 149 150; do
 convert out/sillsill$v.png out/silllow$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/sillcol$v.png
done
convert out/sillcol149.png out/sillcol150.png +append out/V150-comparison.png
convert out/sillother150.png out/silllow150.png -append out/V150-vents.png
