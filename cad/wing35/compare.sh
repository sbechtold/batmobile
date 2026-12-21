# Matching orthographic crops of actual meshes
set -eu
for n in 34 35; do
 d=build/m$n
 convert -background '#171e27' -fill white -font DejaVu-Sans-Bold -pointsize 25 -size 840x64 -gravity center "caption:V$n" build/m35/head$n.png
 convert "$d/side.png" -crop 1030x279+70+17 +repage -resize 840x build/m35/hood$n.png
 convert "$d/side.png" -crop 518x255+1196+0 +repage -resize 840x build/m35/fin$n.png
 convert "$d/rear.png" -crop 470x380+661+0 +repage -resize 840x build/m35/end$n.png
done
cd build/m35
for n in 34 35;do
 convert -background '#171e27' head$n.png hood$n.png fin$n.png end$n.png -append col$n.png
done
convert col34.png -size 8x1384 xc:'#171e27' col35.png +append -quality 92 Batmobile-V35-changes.jpg
