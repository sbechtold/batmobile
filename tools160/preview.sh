set -e
blender -b -t 10 --python-exit-code 1 -P tools160/render.py -- "${@:-160}"
for v in 159 160; do
 convert out/sweepfront$v.png out/sweepref$v.png out/sweepangle$v.png out/sweephood$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sweepcol$v.png
done
convert out/sweepcol159.png out/sweepcol160.png +append out/V160-comparison.png
convert out/sweepref160.png out/sweepfront160.png out/sweepangle160.png out/sweephood160.png -append out/V160-front.png
