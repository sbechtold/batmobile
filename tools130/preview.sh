set -e
blender -b -t 8 -P tools130/render.py
for v in 129 130; do
 convert out/back$v.png out/top$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/col$v.png
done
convert out/col129.png out/col130.png -append out/V130-rear.png
