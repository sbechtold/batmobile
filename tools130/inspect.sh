set -eu
g++ -O3 tools128/rear.cpp -o out/rearview
for i in 129 130; do
 out/rearview out/V$i-shell.stl 1.56 | convert pgm:- -crop 1400x370+35+38 +repage -background '#172435' -gravity North -splice 0x65 -font DejaVu-Sans-Bold -pointsize 32 -fill white -annotate +0+14 "V$i" out/rear-surface$i.png
done
convert out/rear-surface129.png out/rear-surface130.png -append out/V130-surface.png
