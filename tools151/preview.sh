set -e
blender -b -t 10 --python-exit-code 1 -P tools151/render.py -- 151 150
for v in 150 151; do
 convert out/fenderside$v.png out/fenderarch$v.png out/fenderdetail$v.png -append -background '#162232' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 30 -fill white -annotate +0+15 "V$v" out/fendercol$v.png
done
convert out/fendercol150.png out/fendercol151.png +append out/V151-comparison.png
convert out/fenderside151.png out/fenderother151.png -append out/V151-both-sides.png
