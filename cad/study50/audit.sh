set -eu
mkdir -p build/audit50
export TMPDIR=$(realpath build/audit50)
blender --disable-autoexec -b build/m50/Batmobile-V50-study.blend -t 6 --python-exit-code 1 --python cad/study50/audit.py -- "$1" "$TMPDIR" >build/audit50/log
photo=$(realpath "$2")
cd build/audit50
banner(){
 convert -size 1400x73 -background '#17202a' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center "caption:$1" "$2"
}
banner '01     /     Source photograph' a.miff
banner '02     /     Original OBJ' b.miff
banner '03     /     V50' c.miff
convert "$photo" -crop 1460x814+230+255 +repage -resize 1400x780 photo.miff
convert a.miff photo.miff b.miff objrear.png c.miff v50rear.png -append -quality 96 Batmobile-rear-check.jpg
convert b.miff objangle.png c.miff v50angle.png -append -quality 96 Batmobile-fin-check.jpg
