set -e
blender -b -t 10 --python-exit-code 1 -P tools162/render.py -- "${@:-162}"
for v in 161 162; do
 convert out/noselinefront$v.png out/noselineref$v.png out/noselineangle$v.png out/noselinehood$v.png -append -background '#162232' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/noselinecol$v.png
done
convert out/noselinecol161.png out/noselinecol162.png +append out/V162-comparison.png
convert out/noselineref162.png out/noselinefront162.png out/noselineangle162.png out/noselinehood162.png -append out/V162-nose.png
