set -eu
mkdir -p build/m48
export TMPDIR=$(realpath build/m48)
blender --disable-autoexec -b build/m47/Batmobile-V47-study.blend -t 6 --python-exit-code 1 --python cad/study48/rear.py -- build/m48 >build/m48/log
old=$(realpath build/m47)
ref=$(realpath build/m44)
cd build/m48
convert stern.png quarter.png profile.png -background '#20262b' -splice 0x8 -append -quality 96 Batmobile-V48-rear.jpg
convert -size 1400x70 -background '#1b2229' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center 'caption:V47    /    Previous rear' old.miff
convert -size 1400x70 -background '#1b2229' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center 'caption:V48    /    Rear study' new.miff
convert \( old.miff "$old"/stern.png "$old"/quarter.png "$old"/profile.png -append \) \( new.miff stern.png quarter.png profile.png -append \) +append -resize 2100x -quality 96 Batmobile-V48-comparison.jpg
convert -size 1400x70 -background '#1b2229' -fill white -font DejaVu-Sans-Bold -pointsize 32 -gravity center 'caption:V44    /    Original OBJ study' "$ref/rear.png" new.miff rear.png -append -quality 96 Batmobile-V48-angle.jpg
