set -e
blender -b -t 12 --python-exit-code 1 -P tools138/render.py -- 137 138
for v in 137 138; do
 convert out/louverquarter$v.png out/louverside$v.png out/louverflare$v.png -append -background '#162232' -gravity North -splice 0x75 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+16 "V$v" out/louvercol$v.png
done
convert out/louvercol137.png out/louvercol138.png +append out/V138-quarter.png
convert out/louverquarter138.png out/louveropposite138.png -append out/V138-both-sides.png
