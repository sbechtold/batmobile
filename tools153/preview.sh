set -e
blender -b -t 10 --python-exit-code 1 -P tools153/render.py -- 153 152
for v in 152 153; do
 convert out/wellside$v.png out/wellarch$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/wellcol$v.png
done
convert out/wellcol152.png out/wellcol153.png +append out/V153-comparison.png
convert out/wellside153.png out/wellother153.png -append out/V153-both-sides.png
