set -e
blender -b -t 8 -P tools128/render.py
for v in 127 128; do
 convert out/back$v.png out/top$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/col$v.png
done
convert out/col127.png out/col128.png +append out/V128-rear.png
