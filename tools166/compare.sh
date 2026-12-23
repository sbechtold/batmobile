set -e
for v in 165 166; do
 convert out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png out/sideviewside$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol165.png out/sideviewcol166.png +append out/V166-comparison.png
convert out/sideviewside166.png out/sideviewref166.png out/sideviewfront166.png out/sideviewangle166.png out/sideviewhood166.png -append out/V166-nose.png
