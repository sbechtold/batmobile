set -e
blender -b -t 10 --python-exit-code 1 -P tools161/render.py -- "${@:-161}"
for v in 160 161; do
 convert out/bonnetfront$v.png out/bonnetref$v.png out/bonnetangle$v.png out/bonnethood$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/bonnetcol$v.png
done
convert out/bonnetcol160.png out/bonnetcol161.png +append out/V161-comparison.png
convert out/bonnetref161.png out/bonnetfront161.png out/bonnetangle161.png out/bonnethood161.png -append out/V161-hood.png
