set -e
blender -b -t 10 --python-exit-code 1 -P tools158/render.py -- "${@:-158}"
for v in 157 158; do
 convert out/casefront$v.png out/caseref$v.png out/caseangle$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/casecol$v.png
done
convert out/casecol157.png out/casecol158.png +append out/V158-comparison.png
convert out/caseref158.png out/casefront158.png out/caseangle158.png -append out/V158-front.png
