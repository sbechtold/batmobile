set -e
for v in 171 172; do
 convert out/sideviewside$v.png out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol171.png out/sideviewcol172.png +append out/V172-comparison.png
convert out/sideviewside172.png out/sideviewref172.png out/sideviewfront172.png out/sideviewangle172.png out/sideviewhood172.png -append out/V172-nose.png
