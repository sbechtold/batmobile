set -e
for v in 172 173; do
 convert out/sideviewside$v.png out/sideviewref$v.png out/sideviewfront$v.png out/sideviewangle$v.png out/sideviewhood$v.png -append -background '#192839' -gravity North -splice 0x72 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+15 "V$v" out/sideviewcol$v.png
done
convert out/sideviewcol172.png out/sideviewcol173.png +append out/V173-comparison.png
convert out/sideviewside173.png out/sideviewref173.png out/sideviewfront173.png out/sideviewangle173.png out/sideviewhood173.png -append out/V173-nose.png
