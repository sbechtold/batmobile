set -e
blender -b -t 10 --python-exit-code 1 -P tools155/render.py -- "${@:-155}"
for v in 153 154 155; do
 convert out/lampouter$v.png out/lampinner$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/lampcol$v.png
done
convert out/lampcol153.png out/lampcol154.png out/lampcol155.png +append out/V155-comparison.png
convert out/lampface155.png out/lampouter155.png out/lampinner155.png -append out/V155-front.png
