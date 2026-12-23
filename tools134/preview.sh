set -e
blender -b -t 8 -P tools134/render.py -- 133 134
for v in 133 134; do
 convert out/joinquarter$v.png out/joinside$v.png out/joinflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/joincol$v.png
done
convert out/joincol133.png out/joincol134.png +append out/V134-quarter.png
convert out/joinside134.png out/joinopposite134.png -append out/V134-both-sides.png
