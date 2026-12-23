set -e
blender -b -t 12 --python-exit-code 1 -P tools147/render.py -- 147 146
for v in 146 147;do
 convert out/cabhigh$v.png out/cabfront$v.png out/cabside$v.png -append -background '#162232' -gravity North -splice 0x70 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/cabcol$v.png
done
convert out/cabcol146.png out/cabcol147.png +append out/V147-comparison.png
convert out/cabhigh147.png out/cabother147.png -append out/V147-cockpit.png
