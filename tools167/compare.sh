set -e
for v in 166 167; do
 convert out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png out/sideviewside$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol166.png out/sideviewcol167.png +append out/V167-comparison.png
convert out/sideviewside167.png out/sideviewref167.png out/sideviewfront167.png out/sideviewangle167.png out/sideviewhood167.png -append out/V167-nose.png
