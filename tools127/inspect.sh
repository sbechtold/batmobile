set -eu
g++ -O3 tools127/light.cpp -o out/side-light
for v in 126 127; do
 out/side-light out/V$v-shell.stl .65 | convert pgm:- -crop 750x930+75+50 +repage -background '#192333' -gravity North -splice 0x68 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+15 "V$v" out/mesh$v.png
done
convert out/mesh126.png out/mesh127.png +append out/V127-surface.png
