set -e
for v in 164 165; do
 convert out/sideviewside$v.png out/sideviewref$v.png out/sideviewhood$v.png out/sideviewfront$v.png out/sideviewangle$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol164.png out/sideviewcol165.png +append out/V165-comparison.png
convert out/sideviewside165.png out/sideviewref165.png out/sideviewfront165.png out/sideviewangle165.png out/sideviewhood165.png -append out/V165-nose.png
