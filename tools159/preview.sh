set -e
blender -b -t 10 --python-exit-code 1 -P tools159/render.py -- "${@:-159}"
for v in 158 159; do
 convert out/sweepfront$v.png out/sweepref$v.png out/sweepangle$v.png out/sweephood$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sweepcol$v.png
done
convert out/sweepcol158.png out/sweepcol159.png +append out/V159-comparison.png
convert out/sweepref159.png out/sweepfront159.png out/sweepangle159.png out/sweephood159.png -append out/V159-front.png
