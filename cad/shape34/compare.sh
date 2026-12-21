# Optional when both versions' Blender views have been rendered.
set -eu
for n in 33 34; do
 d=build/m$n
 convert -background '#171e27' -fill white -font DejaVu-Sans-Bold -pointsize 25 -size 840x64 -gravity center "caption:V$n" build/m34/head$n.png
 convert "$d/side.png" -crop 790x285+19+102 +repage -resize 840x build/m34/hood$n.png
 convert "$d/top.png" -crop 445x204+782+510 +repage -resize 840x build/m34/duct$n.png
 convert "$d/side.png" -crop 470x251+1234+0 +repage -resize 840x build/m34/fin$n.png
 convert "$d/rear.png" -crop 470x380+661+0 +repage -resize 840x build/m34/end$n.png
done
cd build/m34
convert -background '#171e27' head33.png hood33.png duct33.png fin33.png end33.png -append a.png
convert -background '#171e27' head34.png hood34.png duct34.png fin34.png end34.png -append b.png
convert a.png -size 8x1879 xc:'#171e27' b.png +append -quality 92 Batmobile-V34-changes.jpg
