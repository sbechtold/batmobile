set -e
blender -b -t 10 --python-exit-code 1 -P tools148/render.py -- 148 147
for v in 147 148; do
 convert out/sillsill$v.png out/silllow$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/sillcol$v.png
done
convert out/sillcol147.png out/sillcol148.png +append out/V148-comparison.png
convert out/sillsill148.png out/sillother148.png -append out/V148-both-sides.png
