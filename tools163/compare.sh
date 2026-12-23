set -e
for v in 162 163; do
 convert out/planhood$v.png out/planref$v.png out/planfront$v.png out/planangle$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/plancol$v.png
done
convert out/plancol162.png out/plancol163.png +append out/V163-comparison.png
convert out/planref163.png out/planfront163.png out/planangle163.png out/planhood163.png -append out/V163-nose.png
