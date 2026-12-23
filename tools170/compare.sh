set -e
for v in 169 170; do
 convert out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png out/sideviewside$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol169.png out/sideviewcol170.png +append out/V170-comparison.png
convert out/sideviewside170.png out/sideviewref170.png out/sideviewfront170.png out/sideviewangle170.png out/sideviewhood170.png -append out/V170-nose.png
