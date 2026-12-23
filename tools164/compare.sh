set -e
for v in 163 164; do
 convert out/sideviewhood$v.png out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol163.png out/sideviewcol164.png +append out/V164-comparison.png
convert out/sideviewref164.png out/sideviewfront164.png out/sideviewangle164.png out/sideviewhood164.png -append out/V164-nose.png
