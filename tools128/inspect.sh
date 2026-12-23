set -eu
for source in wing rear; do g++ -O3 tools128/$source.cpp -o out/$source; done
g++ -O3 tools127/light.cpp -o out/side-light
for v in 127 128;do
 out/wing out/V$v-shell.stl .45 |convert pgm:- -crop 385x490+205+122 +repage out/gap$v.png
 out/side-light out/V$v-shell.stl .78 |convert pgm:- -crop 615x490+142+404 +repage out/hump$v.png
 out/rear out/V$v-shell.stl 1.5 |convert pgm:- -resize 1000 out/lip$v.png
 convert out/gap$v.png out/hump$v.png +append out/upper$v.png
 convert out/upper$v.png out/lip$v.png -append -background '#172635' -gravity North -splice 0x70 -font DejaVu-Sans-Bold -pointsize 34 -fill white -annotate +0+14 "V$v" out/check$v.png
done
convert out/check127.png out/check128.png +append out/V128-details.png
