set -e
blender -b -t 10 --python-exit-code 1 -P tools154/render.py -- 154 153
for v in 153 154; do
 convert out/noseside$v.png out/nosearch$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/nosecol$v.png
done
convert out/nosecol153.png out/nosecol154.png +append out/V154-comparison.png
convert out/nosearch154.png out/noseother154.png -append out/V154-intake.png
