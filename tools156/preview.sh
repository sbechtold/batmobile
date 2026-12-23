set -e
blender -b -t 10 --python-exit-code 1 -P tools156/render.py -- "${@:-156}"
for v in 155 156; do
 convert out/brimouter$v.png out/brimside$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/brimcol$v.png
done
convert out/brimcol155.png out/brimcol156.png +append out/V156-comparison.png
convert out/brimface156.png out/brimouter156.png out/brimside156.png -append out/V156-front.png
