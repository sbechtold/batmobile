set -e
for v in 167 168; do
 convert out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png out/sideviewside$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol167.png out/sideviewcol168.png +append out/V168-comparison.png
convert out/sideviewside168.png out/sideviewref168.png out/sideviewfront168.png out/sideviewangle168.png out/sideviewhood168.png -append out/V168-nose.png
