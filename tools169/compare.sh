set -e
for v in 168 169; do
 convert out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewref$v.png out/sideviewhood$v.png out/sideviewside$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol168.png out/sideviewcol169.png +append out/V169-comparison.png
convert out/sideviewside169.png out/sideviewref169.png out/sideviewfront169.png out/sideviewangle169.png out/sideviewhood169.png -append out/V169-nose.png
