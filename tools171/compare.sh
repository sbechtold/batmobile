set -e
for v in 170 171; do
 convert out/sideviewside$v.png out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol170.png out/sideviewcol171.png +append out/V171-comparison.png
convert out/sideviewside171.png out/sideviewref171.png out/sideviewfront171.png out/sideviewangle171.png out/sideviewhood171.png -append out/V171-nose.png
